// Private D3D11 device for the rendered viewport. All calls run on one worker.
#include <d3d11.h>
#include <wrl/client.h>
#include <nvsdk_ngx_helpers.h>
#include <nvsdk_ngx_helpers_d3d.h>

using Microsoft::WRL::ComPtr;
using Texture = ComPtr<ID3D11Texture2D>;
#define API extern "C" __declspec(dllexport)
#define CHECK(call) do { auto code = (call); if (FAILED((HRESULT)code)) return code; } while (0)

struct Preview {
    ComPtr<ID3D11Device> device;
    ComPtr<ID3D11DeviceContext> ctx;
    NVSDK_NGX_Parameter *params = nullptr;
    NVSDK_NGX_Handle *feature = nullptr;
    bool initialized = false;
    Texture color, depth, motion, output, staging;
    unsigned width = 0, height = 0, targetW = 0, targetH = 0;

    ~Preview() {
        if (feature) NVSDK_NGX_D3D11_ReleaseFeature(feature);
        if (params) NVSDK_NGX_D3D11_DestroyParameters(params);
        if (initialized) NVSDK_NGX_D3D11_Shutdown1(device.Get());
    }

    HRESULT texture(Texture &tex, unsigned w, unsigned h, DXGI_FORMAT fmt,
                    unsigned flags = D3D11_BIND_SHADER_RESOURCE) {
        D3D11_TEXTURE2D_DESC desc{};
        desc.Width = w;
        desc.Height = h;
        desc.MipLevels = desc.ArraySize = desc.SampleDesc.Count = 1;
        desc.Format = fmt;
        desc.BindFlags = flags;
        if (!flags) {
            desc.Usage = D3D11_USAGE_STAGING;
            desc.CPUAccessFlags = D3D11_CPU_ACCESS_READ;
        }
        return device->CreateTexture2D(&desc, nullptr, tex.ReleaseAndGetAddressOf());
    }

    unsigned resize(unsigned w, unsigned h, unsigned tw, unsigned th) {
        if (feature) {
            CHECK(NVSDK_NGX_D3D11_ReleaseFeature(feature));
            feature = nullptr;
        }
        width = w;
        height = h;
        targetW = tw;
        targetH = th;
        auto rgba = DXGI_FORMAT_R8G8B8A8_UNORM;
        CHECK(texture(color, w, h, rgba));
        CHECK(texture(depth, w, h, DXGI_FORMAT_R32_FLOAT));
        CHECK(texture(motion, w, h, DXGI_FORMAT_R32G32_FLOAT));
        CHECK(texture(output, tw, th, rgba,
                      D3D11_BIND_SHADER_RESOURCE | D3D11_BIND_UNORDERED_ACCESS));
        CHECK(texture(staging, tw, th, rgba, 0));
        NVSDK_NGX_DLSS_Create_Params create{};
        create.Feature.InWidth = w;
        create.Feature.InHeight = h;
        create.Feature.InTargetWidth = tw;
        create.Feature.InTargetHeight = th;
        create.Feature.InPerfQualityValue = w * 5 < tw * 2 ?
            NVSDK_NGX_PerfQuality_Value_UltraPerformance : NVSDK_NGX_PerfQuality_Value_MaxPerf;
        create.InFeatureCreateFlags = NVSDK_NGX_DLSS_Feature_Flags_MVLowRes |
                                      NVSDK_NGX_DLSS_Feature_Flags_AutoExposure;
        CHECK(NGX_D3D11_CREATE_DLSS_EXT(ctx.Get(), &feature, params, &create));
        return 0;
    }
};

API void destroy(Preview *p) { delete p; }

API unsigned initialize(Preview **out, const wchar_t *path, const wchar_t *cache) {
    Preview *p = *out = new Preview;
    ComPtr<IDXGIFactory1> factory;
    CHECK(CreateDXGIFactory1(IID_PPV_ARGS(&factory)));
    for (unsigned i = 0; ; ++i) {
        ComPtr<IDXGIAdapter1> adapter;
        CHECK(factory->EnumAdapters1(i, &adapter));
        DXGI_ADAPTER_DESC1 desc{};
        CHECK(adapter->GetDesc1(&desc));
        if (desc.VendorId != 0x10de) continue;
        CHECK(D3D11CreateDevice(adapter.Get(), D3D_DRIVER_TYPE_UNKNOWN, nullptr, 0,
            nullptr, 0, D3D11_SDK_VERSION, &p->device, nullptr, &p->ctx));
        break;
    }
    NVSDK_NGX_FeatureCommonInfo info{};
    info.PathListInfo = {&path, 1};
    CHECK(NVSDK_NGX_D3D11_Init_with_ProjectID("034bc149-20a0-4b54-9246-238f803f611e",
        NVSDK_NGX_ENGINE_TYPE_CUSTOM, "1.0", cache, p->device.Get(), &info));
    p->initialized = true;
    CHECK(NVSDK_NGX_D3D11_GetCapabilityParameters(&p->params));
    int available = 0;
    CHECK(p->params->Get(NVSDK_NGX_Parameter_SuperSampling_Available, &available));
    return available ? 0 : E_NOTIMPL;
}

API unsigned upscale(Preview *p, unsigned w, unsigned h, unsigned tw, unsigned th,
                     const void *color, const void *depth, const void *motion,
                     int reset, float jitterX, float jitterY, unsigned char *dst) {
    if (!p->feature || w != p->width || h != p->height || tw != p->targetW || th != p->targetH) {
        CHECK(p->resize(w, h, tw, th));
        reset = 1;
    }
    auto ctx = p->ctx.Get();
    ctx->UpdateSubresource(p->color.Get(), 0, nullptr, color, w * 4, 0);
    ctx->UpdateSubresource(p->depth.Get(), 0, nullptr, depth, w * 4, 0);
    ctx->UpdateSubresource(p->motion.Get(), 0, nullptr, motion, w * 8, 0);
    NVSDK_NGX_D3D11_DLSS_Eval_Params eval{};
    eval.Feature.pInColor = p->color.Get();
    eval.Feature.pInOutput = p->output.Get();
    eval.pInDepth = p->depth.Get();
    eval.pInMotionVectors = p->motion.Get();
    eval.InRenderSubrectDimensions = {w, h};
    eval.InReset = reset;
    eval.InJitterOffsetX = jitterX;
    eval.InJitterOffsetY = jitterY;
    eval.InMVScaleX = eval.InMVScaleY = 1;
    CHECK(NGX_D3D11_EVALUATE_DLSS_EXT(ctx, p->feature, p->params, &eval));
    ctx->CopyResource(p->staging.Get(), p->output.Get());
    D3D11_MAPPED_SUBRESOURCE map{};
    CHECK(ctx->Map(p->staging.Get(), 0, D3D11_MAP_READ, 0, &map));
    for (unsigned y = 0; y < th; ++y)
        memcpy(dst + y * tw * 4, (unsigned char *)map.pData + y * map.RowPitch, tw * 4);
    ctx->Unmap(p->staging.Get(), 0);
    return 0;
}
