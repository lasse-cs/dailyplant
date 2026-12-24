import ReplaceTemplateController from "./controllers/replace_template_controller";
import SwapFocusController from "./controllers/swap_focus_controller";
import { application } from "./main";

application.register("replace-template", ReplaceTemplateController);
application.register("swap-focus", SwapFocusController);
