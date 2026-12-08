@echo off
setlocal EnableDelayedExpansion
REM ===========================================================================
REM  retire_on_drive_2026-11-29.bat - ONE-TIME clean-up of the Drive docx tree
REM  BEFORE the first sync_to_drive.bat run that publishes the final outputs.
REM ===========================================================================
REM  WHY: sync_to_drive.bat job 1 (docx + json) is /E with NO purge, so folders
REM  that were retired, renamed or replaced stay on Drive next to the new ones.
REM  The new General Science, Essential Mathematics and Core Mathematics reuse
REM  the old folder names (e.g. SS2.5_Rates_of_Reactions) with different file
REM  names (Codex_...), so old and new files would sit side by side.
REM
REM  WHAT: MOVES (does not delete) the folders below from
REM      G:\My Drive\CBE Outputs\<Subject>\...
REM  into
REM      G:\My Drive\CBE Outputs\_Retired_2026-11-29\<Subject>\...
REM  Nothing is deleted. Delete _Retired_2026-11-29 yourself when you are sure.
REM  Folders that are not on Drive are skipped. Safe to run twice.
REM
REM  Usage:
REM      scripts\retire_on_drive_2026-11-29.bat preview   list what would move
REM      scripts\retire_on_drive_2026-11-29.bat           move them
REM
REM  Close Drive-synced Word files first. Run this, then sync_to_drive.bat.
REM  The PDF tree needs nothing: sync_to_drive.bat job 2 is /MIR and removes
REM  retired PDF folders by itself.
REM ===========================================================================
set "DRIVE=G:\My Drive\CBE Outputs"
set "RETIRED=%DRIVE%\_Retired_2026-11-29"
set "PREVIEW=0"
if /I "%~1"=="preview" set "PREVIEW=1"
if not exist "%DRIVE%" ( echo ERROR: %DRIVE% not found. & exit /b 1 )
set /a MOVED=0
echo.
echo === Whole subjects replaced by the final outputs (old files would mix with new) ===

call :retire "Core_Mathematics"
call :retire "Essential_Mathematics"
call :retire "General_Science"
echo.
echo === Retired or renamed sub-strand folders ===
call :retire "Biology\SS1.1_Cell_Structure"
call :retire "Biology\SS1.3_Cell_Biology"
call :retire "Maths\SS1.2_Indices"
call :retire "Maths\SS1.3_Quadratic_Equations"
call :retire "Maths\SS1.4_Congruence"
call :retire "Maths\SS2.2_Area_of_Polygons"
call :retire "Maths\SS2.3_Area_of_Part_of_a_Circle"
call :retire "Maths\SS2.4_Surface_Area_and_Volume_of_Solids"
call :retire "Maths\SS3.1_Trigonometry_I"
call :retire "Maths\SS3.2_Rotation"
call :retire "Maths\SS3.3_Vectors_I"
call :retire "Maths\SS3.4_Linear_Motion"
call :retire "Maths\SS4.1_Statistics_I"
call :retire "Maths\SS4.2_Probability_I"

echo.
if "%PREVIEW%"=="1" ( echo Preview only - nothing moved. ) else ( echo Done. Moved !MOVED! folder^(s^) to %RETIRED% )
echo Next: scripts\sync_to_drive.bat preview, then scripts\sync_to_drive.bat
exit /b 0

:retire
set "REL=%~1"
if not exist "%DRIVE%\%REL%" ( echo   skip ^(not on Drive^): %REL% & exit /b 0 )
if "%PREVIEW%"=="1" ( echo   would move: %REL% & exit /b 0 )
for %%P in ("%RETIRED%\%REL%") do if not exist "%%~dpP" mkdir "%%~dpP"
if exist "%RETIRED%\%REL%" ( echo   ALREADY in _Retired, left alone: %REL% & exit /b 0 )
move "%DRIVE%\%REL%" "%RETIRED%\%REL%" >nul
if errorlevel 1 ( echo   FAILED to move: %REL% ) else ( echo   moved: %REL% & set /a MOVED+=1 )
exit /b 0
