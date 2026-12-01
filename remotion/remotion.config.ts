import { Config } from "@remotion/cli/config";

// Chrome Headless Shell local (o ambiente na nuvem não deixa descarregar o do Remotion).
// No PC do João esta linha é ignorada se o ficheiro não existir (o Remotion usa o seu próprio).
import fs from "node:fs";
const LOCAL_SHELL = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
if (fs.existsSync(LOCAL_SHELL)) {
  Config.setBrowserExecutable(LOCAL_SHELL);
}
Config.setVideoImageFormat("jpeg");
Config.setConcurrency(2);
