/**
 * Note: When using the Node.JS APIs, the config file
 * doesn't apply. Instead, pass options directly to the APIs.
 *
 * All configuration options: https://remotion.dev/docs/config
 */

import { Config } from "@remotion/cli/config";

Config.setRspack(true);
Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
Config.setDefaultPremountInSeconds(2);

// Use the Chromium that is pre-installed in the cloud container (remotion.media is not reachable there).
import fs from "node:fs";
const PREINSTALLED_CHROMIUM = "/opt/pw-browsers/chromium";
if (fs.existsSync(PREINSTALLED_CHROMIUM)) {
  Config.setBrowserExecutable(PREINSTALLED_CHROMIUM);
  Config.setChromeMode("chrome-for-testing");
}
