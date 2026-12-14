@echo off
setlocal
set "sdk=%~f1"
set "ngxlib=%sdk%\lib\Windows_x86_64"
set "out=%~dp0..\resources\dlss"
if not exist "%ngxlib%\rel\nvngx_dlss.dll" exit /b 1
if not exist "%out%" mkdir "%out%"
set "work=%~dp0..\build\dlss"
if not exist "%work%" mkdir "%work%"
pushd "%work%" || exit /b 1
cl /nologo /O2 /MT /EHsc /std:c++17 /LD /I"%sdk%\include" "%~dp0dlss.cpp" /link /OUT:refview_dlss.dll "%ngxlib%\x64\nvsdk_ngx_s.lib" d3d11.lib dxgi.lib advapi32.lib user32.lib || exit /b 1
copy /y "refview_dlss.dll" "%out%" || exit /b 1
copy /y "%ngxlib%\rel\nvngx_dlss.dll" "%out%" || exit /b 1
copy /y "%sdk%\LICENSE.txt" "%out%\LICENSE-NVIDIA-DLSS.txt" || exit /b 1
popd
