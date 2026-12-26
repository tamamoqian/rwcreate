#!/usr/bin/env python3

from pathlib import Path
from datetime import datetime


ROOT = Path(__file__).parent.resolve()


DIRECTORIES = [
    "assets",
    "lib",
    "res"
]


EMPTY_FILES = [
    "all-units.template"
]


# ANSI colors

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"



def log(message, level="info"):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    prefix = f"[{timestamp}]"


    if level == "error":

        print(
            f"{RED}{prefix} {message}{RESET}"
        )


    elif level == "success":

        print(
            f"{GREEN}{prefix} {message}{RESET}"
        )


    elif level == "warning":

        print(
            f"{YELLOW}{prefix} {message}{RESET}"
        )


    else:

        print(
            f"{prefix} {message}"
        )



BUILD_SCRIPT = r'''#!/usr/bin/env python3

import re
import zipfile
from pathlib import Path
from datetime import datetime


ROOT = Path(__file__).parent.resolve()

BUILD_DIR = ROOT / "build"


TARGET_FILES = [
    "assets",
    "lib",
    "res",
    "all-units.template",
    "icon.png",
    "mod-info.txt"
]


INI_SUFFIXES = (
    ".ini",
    ".template"
)


MOD_INFO_FILE = "mod-info.txt"


MOD_INFO_REQUIRED_SECTIONS = (
    "mod",
)


MOD_INFO_REQUIRED_KEYS = (
    "title",
    "description",
    "minVersion"
)


MOD_INFO_REQUIRED_MUSIC_KEYS = (
    "sourceFolder",
)


MOD_INFO_SECTIONS = {
    "mod": {
        "title",
        "description",
        "minversion",
        "tags",
        "thumbnail"
    },
    "music": {
        "sourcefolder",
        "whenusingunitsfromthismod_playexclusively",
        "addtonormalplaylist"
    }
}


MOD_INFO_BOOL_KEYS = {
    "whenusingunitsfromthismod_playexclusively",
    "addtonormalplaylist"
}


IMAGE_REFERENCE_KEYS = {
    "image",
    "image_back",
    "image_wreak",
    "image_shield",
    "icon_zoomed_out",
    "icon_build",
    "image_turret",
    "image_shadow",
    "chargeeffectimage",
    "shadowimage",
    "beamimage",
    "beamimagestart",
    "beamimageend",
    "image_end",
    "image_end_shadow",
    "image_foot",
    "image_foot_shadow",
    "image_middle",
    "image_leg",
    "imageshadow",
    "iconimage",
    "iconextraimage",
    "imagestack"
}


MULTI_IMAGE_KEYS = {
    "imagestack"
}


IMAGE_SPECIAL_VALUES = {
    "none",
    "auto",
    "auto_animated",
    "default",
    "random"
}


SOUND_REFERENCE_KEYS = {
    "soundonattackorder",
    "soundonmoveorder",
    "soundonnewselection",
    "soundondeath",
    "shoot_sound",
    "alsoplaysound",
    "playsoundtoplayeronqueue",
    "playsoundatunit",
    "playsoundglobally",
    "playsoundtoplayer"
}


BUILTIN_SOUNDS = {
    "attack",
    "bug_attack",
    "bug_die",
    "building_explode",
    "buiding_explode",
    "cannon_firing",
    "click",
    "click_add",
    "click_remove",
    "firing3",
    "firing4",
    "gun_fire",
    "interface_error",
    "large_gun_fire1",
    "large_gun_fire2",
    "laser_deflect",
    "laser_deflect2",
    "lighting_burst",
    "message",
    "missile_fire",
    "missile_hit",
    "move",
    "nuke_explode",
    "nuke_launch",
    "plasma_fire",
    "plasma_fire2",
    "tank_firing",
    "unit_explode",
    "unit_explode_old",
    "warning"
}


VALUE_TYPE_RULES = {
    "action|bool": "addwaypoint_position_fromaction addwaypoint_prepend addwaypoint_target_mapmustbereachable ai_ishighpriority allowmultipleinqueue alwayssinglepress attachments_disconnect attachments_unload canplayercancel clearactivewaypoint clearallactioncooldowns clearallwaypoints debugmessage disconnectfromparent displayremainingstockpile extralaghidinginui finishplayinglastanimation forceunloadtransportnow highpriorityqueue isalsoviewablebyallies isalsoviewablebyenemies onlyoneunitatatime playanimationifnotplaying resettodefaulttags resetunitstats startunloadingtransport stoplastanimation switchtoaggressiveteam switchtoneutralteam takeresources_directtransferstoppingatzero takeresources_discardcollected takeresources_excludeunitswithoutallresources takeresources_includeparent takeresources_includeunitsintransport takeresources_keepresourcesontarget unitshowninuiwithhpbar unitshowninuiwithprogressbar whenbuilding_cannotmove whenbuilding_rotateto_aimatactiontarget whenbuilding_rotateto_orbackwards whenbuilding_rotateto_waittillrotated",
    "action|color": "globalmessage_textcolor iconextracolor",
    "action|float": "addenergy addwaypoint_target_nearestunit_maxrange convertresource_multiplyamountby pos resourceamount_multiplyby resourceamount_setvalue setbodyrotation setbuilt takeresources_includeunitswithinrange whenbuilding_rotateto",
    "action|int": "addwaypoint_target_randomunit_maxrange attachments_deletenumunits convertresource_maxamount convertresource_minamount deletenumunitsfromtransport fireturretxatground_count forceunloadtransportnow_onlyonslot takeresources_maxunits",
    "action|int_list": "addwaypoint_position_randomoffsetfromself addwaypoint_position_relativeoffsetfromself offsetselfabsolute",
    "action|point": "addwaypoint_position_offsetfromself fireturretxatground_withoffset",
    "action|time": "addactioncooldowntime addallactioncooldownstime addwaypoint_maxtime buildspeed",
    "ai|bool": "disableuse lowprioritytargetforotherunits notpassivelytargetedbyotherunits useasattacker useasbuilder useasharvester useastransport whenusingasharvester_includeotherharvestercounts",
    "ai|float": "ai_upgradepriority buildpriority noneglobalextrapriority noneinbaseextrapriority recommendedineachbasepriorityifunmet",
    "ai|int": "maxeachbase maxglobal recommendedineachbasenum whenusingasharvester_recommendedglobal whenusingasharvester_recommendedineachbase",
    "animation|bool": "pingpong",
    "animation|float": "direction_starting direction_units keyframetimescale onactionsqueuedunitplayat scale_end scale_start speed",
    "animation|int": "direction_stridex direction_stridey end start",
    "animation|time": "blendin blendout",
    "attachment|bool": "addtransportedunits alwaysallowedtoattackparentsmaintarget canattack canbeattackedanddamaged createincompleteifparentis deattachifwantingtomove isunselectable isvisible keepalivewhenparentdies keepwaypointsneedingmovement locklegmovement lockrotation onparentteamchangekeepcurrentteam prioritizeparentsmaintarget redirectdamagetoparent redirectdamagetoparent_shieldonly resetrotationwhennotattacking rotatewithparent setdrawlayeronbottom setdrawlayerontop smoothlyblendpositionwhenexistingunitadded",
    "attachment|float": "height idledirreversing x y",
    "attachment|int": "idledir",
    "attack|bool": "canattack dieonattack disablepassivetargeting isfixedfiring ismelee removeonattack showrangeuiguide stoptargetingafterfiring turretmultitargeting turretrotatewithbody",
    "attack|float": "aimoffsetspread maxattackrange shootdamagemultiplier shootdelay shootdelaymultiplier turretsize turretturnspeed",
    "attack|int": "meleeengangementdistance",
    "canbuild|bool": "forcenano",
    "canbuild|float": "pos",
    "canbuild|int": "tech",
    "core|bool": "action_#_whenbuilding_cannotmove autorepair autotriggercooldowntime_allowdangeroushighcpu builtfrom_#_forcenano cannotbedamaged cannotbedirectlyattacked cannotbegivenordersbyplayer canreclaimresources canrepairbuildings canrepairunits converttoneutralifnottransporting createneutral createonaggressiveteam dieonconstruct dieonzeroenergy disableallunitcollisions disabledeathonzerohp dont_load energyneedstorechargetofull exitheightignoreparent experimental explodeondeath explodeondeathgroundcollision hidescorchmark ignoreinunitcapcalculation isbio isbug isbuilder isbuilding islocked islockedifgamemodenonuke ispickablestartingunit isunrepairableunit isunselectable isunselectableastarget nanorangeforreclaimismelee nanorangeforrepairismelee nukeondeath nukeondeathdisablewhennonuke placeonlyonrespool shielddisplayonlydeflection showineditor showonminimap showonminimaptoenemies startfallingwhenstartingunit startshieldatzero stayneutral switchpricewithstreamingcost transportunitsblockairandwaterunits transportunitsblockothertransports transportunitseachunitalwaysusessingleslot transportunitskeepwaypoints transportunitsonteamchangekeepcurrentteam unitsspawnedondeath_settoteamoflastattacker whileneutralconverttotransportedteam whileneutraltransportanyteam",
    "core|float": "action_#_addenergy action_#_pos buildingtofootprintoffsetx buildingtofootprintoffsety builtfrom_#_pos energymax energyregen energyregenwhenrecharging energystartingpercentage exit_diroffset exit_heightoffset exit_moveawayamount exit_x exit_y globalscale nanobuildspeed nanofactoryspeed nanorepairspeed nukeondeathdamage nukeondeathrange resourcerate selfbuildrate selfregenrate shielddeflectiondisplayrate shieldregen strictlevel transportunitshealby transportunitsunloaddelaybetweeneachunit",
    "core|int": "action_#_price armour armourmindamagetokeep buildingselectionoffset canreclaimresourcesnextsearchrange displayradius extrabuildrangewhenbuildingthis fogofwarsightrange fogofwarsightrangewhilenotbuilt generation_credits generation_delay mass maxhp maxshield maxtransportingunits nanorange nanorangeforreclaim nanorangeforrepair numbitsondeath price radius resourcemaxconcurrentreclaimingthis shieldrenderradius softcollisiononall streamingcost techlevel transportslotsneeded uitargetradius",
    "core|int_list": "constructionfootprint displayfootprint footprint",
    "core|time": "autotriggercooldowntime buildspeed",
    "effect|bool": "alwaystartdiratzero animateframelooping animateframepingpong atmospheric attachedtounit createwhenoffscreen createwhenoverland createwhenoverliquid createwhenzoomedout drawunderunits fadeout liveafterattacheddies physics shadow showinfog",
    "effect|color": "color",
    "effect|float": "alpha delayedstarttimer delayedstarttimerrandom diroffset diroffsetrandom dirspeed dirspeedrandom fadeintime hoffset hoffsetrandom hspeed hspeedrandom life liferandom physicsgravity scalefrom scaleto spawnchance teamcolorratio xoffsetabsolute xoffsetabsoluterandom xoffsetrelative xoffsetrelativerandom xspeedabsolute xspeedabsoluterandom xspeedrelative xspeedrelativerandom yoffsetabsolute yoffsetabsoluterandom yoffsetrelative yoffsetrelativerandom yspeedabsolute yspeedabsoluterandom yspeedrelative yspeedrelativerandom",
    "effect|int": "animateframeend animateframestart frameindex frameindexrandom total_frames",
    "effect|time": "animateframespeed animateframespeedrandom",
    "global_resource|bool": "displayroundeddown displaywhenzero hidden",
    "global_resource|color": "displaycolor",
    "global_resource|float": "priority",
    "graphics|bool": "animation_type_pingpong disablelowhpfire disablelowhpsmoke dusteffect dusteffectreverse icon_zoomed_out_nevershow image_back_always_use_full_image image_shadow_frames lock_body_rotation_with_main_turret lock_leg_rotation_with_main_turret lock_shadow_rotation_with_main_turret movementeffectreverseflipeffects rotate_with_direction showenergybar showhealthbar showqueuebar showshieldbar showtransportbar splasteffect splasteffectreverse teamcolorsonturret teamcolorsusehue",
    "graphics|float": "animation_direction_starting animation_direction_units animation_type_scale_end animation_type_scale_start animation_type_speed imagescale movementeffectrate reclaimeffectrate repaireffectrate scaleimagesto scaleturretimagesto shadowoffsetx shadowoffsety turretimagescale whenbeingbuiltmaketransparenttill",
    "graphics|int": "animation_direction_stridex animation_direction_stridey animation_type_end animation_type_start default_frame frame_height frame_width image_offsetx image_offsety total_frames",
    "legarm|bool": "draw_foot_on_top drawfootwhenzoomedout drawlegwhenzoomedout drawoverbody drawunderallunits dust_effect favouroppositesideneighbours hold_moveonlyiffurthest holddismin_checkneighbours image_end_teamcolors lockmovement",
    "legarm|float": "attach_x attach_y drawdiroffset estimatingpositionmultiplier hardlimit heightspeed holddismax holddismin movespeed movewarmup resetangle rotatespeed spinrate x y",
    "legarm|int": "copyfrom enddiroffset holddismin_maxmovinglegs",
    "movement|bool": "ignoremoveorders joinsgroupformations landonground moveignoringbody moveslidingmode slowdeathfall",
    "movement|float": "fallingacceleration fallingaccelerationdead heightchangerate maxturnspeed moveaccelerationspeed movedecelerationspeed movespeed reversespeedpercentage startingheightoffset targetheight targetheightdrift turnacceleration",
    "movement|int": "moveslidingdir",
    "placementrule|bool": "blocksplacement checkeachtile excludeincompletebuildings excludenonbuildings",
    "placementrule|float": "searchdistance searchoffsetx searchoffsety",
    "placementrule|int": "ammo hasflag hasmissingflag maxcount mincount setflag unsetflag",
    "projectile|bool": "alwaysvisibleinfog areadamagenofalloff areahitairandlandatsametime areahitunderwateralways arearadiusfromedge autotargetingondeadtarget ballistic beamimageendrotated beamimagestartrotated converthittosourceteam disableleadtargeting drawunderunits explodeonendoflife flameweapon hitsound ignoreparentshootdamagemultiplier instant instantreuselast instantreuselast_alsochangeturretaim instantreuselast_keepareadamagelist invisible largehiteffect lasereffect lightcastonground lightingeffect movewithparent nukeweapon retargetinginflight shouldrevealfog targetground teleportsource turnspeedwhennear",
    "projectile|color": "color lightcolor",
    "projectile|float": "areaexpandtime arearadius autotargetingondeadtargetlead ballistic_delaymove_height ballistic_height beamimageoffsetrate buildingdamagemultiplier deflectionpower drawsize gravity hulldamagemultiplier initialunguidedspeedheight initialunguidedspeedx initialunguidedspeedy leadtargetingspeedcalculation lightsize mutatorx_areadamagemultiplier mutatorx_directdamagemultiplier pushforce pushvelocity retargetinginflightsearchlead shielddamagemultiplier shielddefectionmultiplier speed speedspread sweepoffset sweepoffsetfromtargetradius sweepspeed targetground_includetargetheight targetgroundheightoffset targetgroundspread targetspeed targetspeedacceleration teamcolorratio teamcolorratio_sourceratio traileffectrate turnspeed wobbleamplitude wobblefrequency",
    "projectile|int": "areadamage areaignoreunitscloserthan armourignoreamount autotargetingondeadtargetrange directdamage drawtype frame life retargetinginflightsearchrange unloaduptoxunitsfromsource",
    "projectile|time": "delayedstarttimer retargetinginflightsearchdelay",
    "resource|bool": "displayroundeddown equivalentglobalresourceforai hidden",
    "turret|bool": "canshoot clearturrettargetafterfiring image_applyteamcolors interceptprojectile_removetargetlifeonly ismainnanoturret onshoot_freezebodymovementfor shouldresetturret showrangeuiguide slave warmupnoreset",
    "turret|color": "shoot_light",
    "turret|float": "aimoffsetspread barrelheight barrelx barrely canattackmaxangle delay energyusage idledir idledirreversing idlespin idlesweepaddrandomdelay idlesweepdelay idlesweepspeed image_drawoffsetx image_drawoffsety laserdefenceenergyuse limitingangle limitingminrange limitingrange recoiloffset recoilouttime recoilreturntime shoot_sound_vol size turnspeed turnspeedacceleration turnspeeddeceleration warmup warmupcalldownrate warmupshootdelaytransfer x y",
    "turret|int": "idlesweepaddrandomangle idlesweepangle interceptprojectiles_andoverheight interceptprojectiles_andtargetinggroundunderdistance interceptprojectiles_andunderdistance unloaduptoxunitsandgiveattackorder"
}


ERROR_COUNT = 0
WARNING_COUNT = 0


BUILTIN_RESOURCE_NAMES = {"credits", "credit", "hp", "shield", "energy", "ammo"}
AVAILABLE_RESOURCE_NAMES = set(BUILTIN_RESOURCE_NAMES)


INT_VALUE_RE = re.compile(r"^[+-]?\d+$")
NUMERIC_VALUE_RE = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$")
FLOAT_VALUE_RE = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?(?:\s*s)?$", re.I)
COLOR_VALUE_RE = re.compile(r"^#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
BOOL_VALUES = {"true", "false", "1", "0"}


# ANSI colors
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"



def log(message, level="info"):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    prefix = f"[{timestamp}]"


    if level == "error":

        print(
            f"{RED}{prefix} {message}{RESET}"
        )


    elif level == "success":

        print(
            f"{GREEN}{prefix} {message}{RESET}"
        )


    elif level == "warning":

        print(
            f"{YELLOW}{prefix} {message}{RESET}"
        )


    else:

        print(
            f"{prefix} {message}"
        )


def report_issue(path, line_no, message, level="error"):

    global ERROR_COUNT, WARNING_COUNT

    try:

        relative_path = path.relative_to(ROOT)

    except ValueError:

        relative_path = path


    location = str(relative_path)

    if line_no:

        location = f"{location}:{line_no}"


    log(
        f"{location}: {message}",
        level
    )


    if level == "error":

        ERROR_COUNT += 1

    else:

        WARNING_COUNT += 1



def read_text_lines(path):

    try:

        content = path.read_text(
            encoding="utf-8-sig"
        )

    except UnicodeDecodeError:

        report_issue(
            path,
            0,
            "File is not valid UTF-8",
            "error"
        )

        return None


    except OSError as e:

        report_issue(
            path,
            0,
            f"Failed to read file: {e}",
            "error"
        )

        return None


    return content.splitlines()



def format_relative_path(path):

    try:

        return str(path.relative_to(ROOT))

    except ValueError:

        return str(path)



def strip_path_prefixes(value):

    result = value.strip()
    rooted = False
    shared = False


    while True:

        upper = result.upper()


        if upper.startswith("SHADOW:"):

            result = result[len("SHADOW:"):].strip()
            continue


        if upper.startswith("ROOT:"):

            result = result[len("ROOT:"):].strip()
            rooted = True
            continue


        if upper.startswith("SHARED:"):

            result = result[len("SHARED:"):].strip()
            shared = True
            continue


        break


    return result, rooted, shared



def resolve_reference_path(value, base_dir):

    target, rooted, _ = strip_path_prefixes(value)
    target = target.replace("\\", "/").lstrip("/")


    if rooted:

        return ROOT / target


    return base_dir / target



def can_validate_reference(value):

    target, _, _ = strip_path_prefixes(value)


    if not target:

        return False


    if "${" in target or "%{" in target or "<" in target or ">" in target:

        return False


    return True



def check_reference_file(path, line_no, raw_value, base_dir, kind):

    if not can_validate_reference(raw_value):

        return


    _, _, shared = strip_path_prefixes(raw_value)


    if shared:

        return


    resolved = resolve_reference_path(raw_value, base_dir)


    if not resolved.is_file():

        report_issue(
            path,
            line_no,
            f"Referenced {kind} not found: {raw_value} (resolved to {format_relative_path(resolved)})",
            "error"
        )



def check_reference_directory(path, line_no, raw_value, base_dir, kind):

    if not can_validate_reference(raw_value):

        return


    resolved = resolve_reference_path(raw_value, base_dir)


    if not resolved.is_dir():

        report_issue(
            path,
            line_no,
            f"Referenced {kind} not found: {raw_value} (resolved to {format_relative_path(resolved)})",
            "error"
        )



def validate_image_reference(path, line_no, raw_value, base_dir, multiple=False):

    values = raw_value.split(",") if multiple else [raw_value]


    for item in values:

        item = item.strip()

        if not can_validate_reference(item):

            continue


        target, _, _ = strip_path_prefixes(item)


        if target.lower() in IMAGE_SPECIAL_VALUES:

            continue


        check_reference_file(
            path,
            line_no,
            item,
            base_dir,
            "image file"
        )



def validate_sound_reference(path, line_no, raw_value, base_dir):

    for item in raw_value.split(","):

        item = item.strip()


        if not item:

            continue


        match = re.match(r"^(.*):([0-9]*\.?[0-9]+)$", item)


        if match:

            item = match.group(1).strip()


        if not item or not can_validate_reference(item):

            continue


        target, rooted, shared = strip_path_prefixes(item)
        target = target.replace("\\", "/")
        lower = target.lower()


        if (
            rooted
            or shared
            or "/" in target
            or lower.endswith(".ogg")
            or lower.endswith(".wav")
        ):

            check_reference_file(
                path,
                line_no,
                item,
                base_dir,
                "sound file"
            )

            continue


        if lower in ("none", "auto"):

            continue


        if lower in BUILTIN_SOUNDS:

            continue


        if "." in lower:

            check_reference_file(
                path,
                line_no,
                item,
                base_dir,
                "sound file"
            )

            continue


        report_issue(
            path,
            line_no,
            f"Unknown built-in sound: {item}",
            "error"
        )



def normalize_type_section(section_name):

    lower = section_name.strip().lower()


    if lower == "core":

        return "core"


    prefix_sections = (
        ("canbuild", "canbuild"),
        ("graphics", "graphics"),
        ("attack", "attack"),
        ("turret", "turret"),
        ("projectile", "projectile"),
        ("movement", "movement"),
        ("attachment", "attachment"),
        ("animation", "animation"),
        ("placementrule", "placementrule"),
        ("global_resource", "global_resource"),
        ("globalresource", "global_resource"),
        ("resource", "resource")
    )


    for prefix, name in prefix_sections:

        if lower == prefix or lower.startswith(prefix + "_"):

            return name


    if lower == "ai" or lower.startswith("ai_"):

        return "ai"


    if lower in ("action", "hiddenaction") or lower.startswith(("action_", "hiddenaction_", "hidden_action_")):

        return "action"


    if lower == "effect" or lower.startswith("effect_"):

        return "effect"


    if lower.startswith(("leg_", "arm_")):

        return "legarm"


    return lower



def key_pattern_to_regex(pattern):

    regex = pattern.lower()
    regex = regex.replace("animation_type_", "animation_[a-z0-9_]+_")
    regex = regex.replace("mutatorx_", "mutator[a-z0-9_]*_")
    regex = regex.replace("#", r"\d+")


    return re.compile("^" + regex + "$")



def build_compiled_value_type_rules():

    compiled = {}


    for group, patterns in VALUE_TYPE_RULES.items():

        section_name, expected_type = group.split("|", 1)
        bucket = compiled.setdefault(section_name, [])


        for pattern in patterns.split():

            bucket.append((
                key_pattern_to_regex(pattern),
                expected_type,
                pattern
            ))


    return compiled


COMPILED_VALUE_TYPE_RULES = build_compiled_value_type_rules()



def is_valid_typed_value(key_lower, expected_type, value):

    text = value.strip()


    if "${" in text or "%{" in text:

        return True


    if expected_type == "bool":

        if key_lower == "landonground" and text.lower() == "onlyidle":

            return True


        return text.lower() in BOOL_VALUES


    if expected_type == "int":

        if key_lower == "unsetflag":

            return bool(re.fullmatch(r"\d+(?:-\d+)?", text))


        return bool(INT_VALUE_RE.fullmatch(text))


    if expected_type in ("float", "time"):

        return bool(FLOAT_VALUE_RE.fullmatch(text))


    if expected_type == "color":

        return bool(COLOR_VALUE_RE.fullmatch(text))


    if expected_type == "int_list":

        parts = [part.strip() for part in text.split(",")]

        return bool(parts) and all(part and INT_VALUE_RE.fullmatch(part) for part in parts)


    if expected_type == "point":

        parts = [part.strip() for part in text.split(",")]

        return len(parts) == 2 and all(part and NUMERIC_VALUE_RE.fullmatch(part) for part in parts)


    return True



def collect_declared_resource_names(paths):

    names = set(BUILTIN_RESOURCE_NAMES)


    for path in paths:

        for raw_line in read_text_lines(path):

            line = raw_line.strip()


            if not (line.startswith("[") and line.endswith("]")):

                continue


            section_name = line[1:-1].strip()
            lower = section_name.lower()
            matched_prefix = None


            for prefix in ("global_resource_", "globalresource_", "resource_"):

                if lower.startswith(prefix):

                    matched_prefix = prefix
                    break


            if matched_prefix is None:

                continue


            resource_name = section_name[len(matched_prefix):].strip().lower()


            if resource_name:

                names.add(resource_name)


    return names



def is_valid_price_value(value):

    parts = [part.strip() for part in value.split(",")]


    if not parts or any(not part for part in parts):

        return False


    for part in parts:

        if INT_VALUE_RE.fullmatch(part):

            continue


        if "=" not in part:

            return False


        name, amount = part.split("=", 1)
        name = name.strip()
        amount = amount.strip()


        if not name or name.lower() not in AVAILABLE_RESOURCE_NAMES:

            return False


        if not INT_VALUE_RE.fullmatch(amount):

            return False


    return True



def validate_value_types(path, sections):

    for section_key, section in sections.items():

        type_section = normalize_type_section(section["name"])
        rules = COMPILED_VALUE_TYPE_RULES.get(type_section, ())


        for lookup_key, entry in section["keys"].items():

            key, value, line_no = entry
            text = value.strip()


            if type_section == "core" and lookup_key == "class":

                if text != "CustomUnitMetadata":

                    report_issue(
                        path,
                        line_no,
                        f"Invalid class value for '{key}': expected CustomUnitMetadata, got '{text}'",
                        "error"
                    )

                continue


            if lookup_key == "price":

                if not is_valid_price_value(text):

                    report_issue(
                        path,
                        line_no,
                        f"Invalid price value for '{key}': expected a pure number or valid resource values, got '{text}'",
                        "error"
                    )

                continue


            if not rules:

                continue


            for key_regex, expected_type, pattern in rules:

                if key_regex.fullmatch(lookup_key):

                    if not is_valid_typed_value(lookup_key, expected_type, text):

                        report_issue(
                            path,
                            line_no,
                            f"Invalid {expected_type} value for '{key}': '{text}'",
                            "error"
                        )

                    break



def validate_ini_references(path, sections):

    base_dir = path.parent


    for section_key, section in sections.items():

        keys = section["keys"]


        if section_key == "core":

            copy_from = keys.get("copyfrom")
            dont_load = keys.get("dont_load")
            skip_copy_from = False


            if dont_load is not None:

                skip_copy_from = dont_load[1].strip().lower() in ("true", "1")


            if copy_from is not None and not skip_copy_from:

                for item in copy_from[1].split(","):

                    item = item.strip()


                    if not item:

                        continue


                    check_reference_file(
                        path,
                        copy_from[2],
                        item,
                        base_dir,
                        "copyFrom file"
                    )


        for lookup_key, entry in keys.items():

            key, value, line_no = entry


            if not value:

                continue


            if lookup_key in IMAGE_REFERENCE_KEYS:

                validate_image_reference(
                    path,
                    line_no,
                    value,
                    base_dir,
                    lookup_key in MULTI_IMAGE_KEYS
                )

            elif lookup_key in SOUND_REFERENCE_KEYS:

                validate_sound_reference(
                    path,
                    line_no,
                    value,
                    base_dir
                )



def validate_mod_info(path, sections, section_order):

    for required_section in MOD_INFO_REQUIRED_SECTIONS:

        if required_section not in sections:

            report_issue(
                path,
                0,
                f"Missing required section [{required_section}]",
                "error"
            )


    for section_key in section_order:

        if section_key not in MOD_INFO_SECTIONS:

            section = sections[section_key]

            report_issue(
                path,
                section["line"],
                f"Unknown section [{section['name']}] in {MOD_INFO_FILE}",
                "warning"
            )


    mod_section = sections.get("mod")

    if mod_section is not None:

        keys = mod_section["keys"]


        for required_key in MOD_INFO_REQUIRED_KEYS:

            entry = keys.get(required_key.lower())

            if entry is None:

                report_issue(
                    path,
                    mod_section["line"],
                    f"Missing required key '{required_key}' in [mod]",
                    "error"
                )

            elif not entry[1]:

                report_issue(
                    path,
                    entry[2],
                    f"Required key '{required_key}' in [mod] cannot be empty",
                    "error"
                )


        for lookup_key, (key, value, line_no) in keys.items():

            if lookup_key not in MOD_INFO_SECTIONS["mod"]:

                report_issue(
                    path,
                    line_no,
                    f"Unknown key '{key}' in [mod]",
                    "warning"
                )


            if lookup_key == "minversion" and value:

                if not re.fullmatch(r"\d+(\.\d+)*", value):

                    report_issue(
                        path,
                        line_no,
                        f"Invalid minVersion '{value}', expected a version number such as 1.15",
                        "error"
                    )


            if lookup_key == "thumbnail" and value:

                target, _, _ = strip_path_prefixes(value)


                if target.lower() not in IMAGE_SPECIAL_VALUES:

                    check_reference_file(
                        path,
                        line_no,
                        value,
                        ROOT,
                        "thumbnail image"
                    )


    music_section = sections.get("music")

    if music_section is not None:

        keys = music_section["keys"]


        for required_key in MOD_INFO_REQUIRED_MUSIC_KEYS:

            entry = keys.get(required_key.lower())

            if entry is None:

                report_issue(
                    path,
                    music_section["line"],
                    f"Missing required key '{required_key}' in [music]",
                    "error"
                )

            elif not entry[1]:

                report_issue(
                    path,
                    entry[2],
                    f"Required key '{required_key}' in [music] cannot be empty",
                    "error"
                )


        for lookup_key, (key, value, line_no) in keys.items():

            if lookup_key not in MOD_INFO_SECTIONS["music"]:

                report_issue(
                    path,
                    line_no,
                    f"Unknown key '{key}' in [music]",
                    "warning"
                )

            elif lookup_key in MOD_INFO_BOOL_KEYS:

                if value.lower() not in ("true", "false", "1", "0"):

                    report_issue(
                        path,
                        line_no,
                        f"Invalid boolean value for '{key}': {value}",
                        "error"
                    )


            if lookup_key == "sourcefolder" and value:

                for item in value.split(","):

                    item = item.strip()


                    if not item:

                        continue


                    check_reference_directory(
                        path,
                        line_no,
                        item,
                        ROOT,
                        "music sourceFolder"
                    )



def validate_ini_file(path, mod_info=False, default_strict_level=0.0):

    lines = read_text_lines(path)

    if lines is None:

        return 0.0


    section_name = None
    section_key = None
    in_multiline = False
    multiline_start = 0
    multiline_entry = None
    sections = {}
    section_order = []
    duplicates = []
    strict_level = 0.0


    for line_no, raw_line in enumerate(lines, 1):

        line = raw_line.strip()


        if in_multiline:

            if '"""' in line:

                closing_index = line.find('"""')


                if multiline_entry is not None:

                    multiline_entry[1] += line[:closing_index]


                in_multiline = False
                multiline_entry = None

            elif multiline_entry is not None:

                multiline_entry[1] += line

            continue


        if not line:

            continue


        if line.startswith("#"):

            continue


        if line.startswith("＃"):

            report_issue(
                path,
                line_no,
                "Full-width '＃' used for comment; use half-width '#'",
                "error"
            )

            continue


        if line.startswith(";") or line.startswith("；"):

            report_issue(
                path,
                line_no,
                "Invalid comment syntax; comments must start with '#'",
                "error"
            )

            continue


        if line.startswith("[") or line.startswith("［") or line.startswith("【"):

            if line.startswith("［") or line.startswith("【"):

                report_issue(
                    path,
                    line_no,
                    "Full-width bracket used in section header; use half-width '[' and ']'",
                    "error"
                )

                continue


            if not line.endswith("]"):

                if "］" in line or "】" in line:

                    report_issue(
                        path,
                        line_no,
                        "Full-width bracket used in section header; use half-width '[' and ']'",
                        "error"
                    )

                else:

                    report_issue(
                        path,
                        line_no,
                        "Invalid section header, expected [section]",
                        "error"
                    )

                continue


            name = line[1:-1]


            if not name.strip():

                report_issue(
                    path,
                    line_no,
                    "Section name cannot be empty",
                    "error"
                )

                continue


            if any(char.isspace() for char in name):

                report_issue(
                    path,
                    line_no,
                    f"Section name cannot contain whitespace: [{name}]",
                    "error"
                )

                continue


            if "[" in name or "]" in name:

                report_issue(
                    path,
                    line_no,
                    f"Invalid section name: [{name}]",
                    "error"
                )

                continue


            section_name = name
            section_key = name.lower()


            if section_key in sections:

                duplicates.append((
                    line_no,
                    f"Duplicate section [{name}] (first defined at line {sections[section_key]['line']})"
                ))

            else:

                sections[section_key] = {
                    "name": name,
                    "line": line_no,
                    "keys": {}
                }

                section_order.append(section_key)


            continue


        colon_index = line.find(":")
        equals_index = line.find("=")

        positions = [
            index
            for index in (colon_index, equals_index)
            if index != -1
        ]


        if not positions:

            if "：" in line or "＝" in line:

                report_issue(
                    path,
                    line_no,
                    "Full-width separator found; use half-width ':' or '='",
                    "error"
                )

            elif "]" in line:

                report_issue(
                    path,
                    line_no,
                    "Invalid section header, expected [section]",
                    "error"
                )

            else:

                report_issue(
                    path,
                    line_no,
                    "Invalid line, expected 'key:value' or 'key=value'",
                    "error"
                )

            continue


        separator_index = min(positions)
        key = line[:separator_index].strip()
        value = line[separator_index + 1:].strip()


        if not key:

            report_issue(
                path,
                line_no,
                "Missing key name before separator",
                "error"
            )

            continue


        if "：" in key or "＝" in key:

            report_issue(
                path,
                line_no,
                f"Key contains full-width punctuation: {key}",
                "error"
            )

            continue


        key_parts = key.split(None, 1)

        if key_parts[0] in ("@define", "@global"):

            if len(key_parts) != 2 or not key_parts[1] or any(char.isspace() for char in key_parts[1]):

                report_issue(
                    path,
                    line_no,
                    f"Directive {key_parts[0]} requires a single variable name",
                    "error"
                )

                continue

        elif any(char.isspace() for char in key):

            report_issue(
                path,
                line_no,
                f"Key cannot contain whitespace: {key}",
                "error"
            )

            continue

        elif "[" in key or "]" in key:

            report_issue(
                path,
                line_no,
                f"Key cannot contain brackets: {key}",
                "error"
            )

            continue


        current_entry = None


        if section_name is None:

            report_issue(
                path,
                line_no,
                f"Key '{key}' is defined outside of any section",
                "error"
            )

        else:

            keys = sections[section_key]["keys"]
            lookup_key = key.lower()


            if lookup_key in keys:

                duplicates.append((
                    line_no,
                    f"Duplicate key '{key}' in section [{section_name}] (first defined at line {keys[lookup_key][2]})"
                ))

            else:

                current_entry = [key, value, line_no]
                keys[lookup_key] = current_entry


        if key.lower() == "strictlevel":

            try:

                strict_level = max(
                    strict_level,
                    float(value)
                )

            except ValueError:

                report_issue(
                    path,
                    line_no,
                    f"strictLevel must be a number, got: {value}",
                    "error"
                )


        if value.count('"""') % 2 == 1:

            in_multiline = True
            multiline_start = line_no


            if current_entry is not None:

                opening_index = value.find('"""')
                current_entry[1] = (
                    value[:opening_index]
                    +
                    value[opening_index + 3:]
                )
                multiline_entry = current_entry


    if in_multiline:

        report_issue(
            path,
            multiline_start,
            "Unclosed multi-line string",
            "error"
        )


    if mod_info:

        strict_level = max(strict_level, 1.0, default_strict_level)

    else:

        strict_level = max(strict_level, default_strict_level)


    for line_no, message in duplicates:

        if strict_level >= 1:

            report_issue(
                path,
                line_no,
                message,
                "error"
            )

        else:

            report_issue(
                path,
                line_no,
                message,
                "warning"
            )


    if mod_info:

        validate_mod_info(
            path,
            sections,
            section_order
        )

    else:

        validate_ini_references(
            path,
            sections
        )

        validate_value_types(
            path,
            sections
        )


    return strict_level



def collect_ini_files():

    files = []


    for directory_name in ("assets", "lib", "res"):

        directory = ROOT / directory_name

        if not directory.is_dir():

            continue


        for path in directory.rglob("*"):

            if path.is_file() and path.suffix.lower() in INI_SUFFIXES:

                files.append(path)


    return sorted(set(files))



def validate_project():

    global ERROR_COUNT, WARNING_COUNT, AVAILABLE_RESOURCE_NAMES

    ERROR_COUNT = 0
    WARNING_COUNT = 0


    ini_files = collect_ini_files()
    template_path = ROOT / "all-units.template"
    global_strict_level = 0.0
    checked_count = len(ini_files)


    resource_paths = list(ini_files)


    if template_path.is_file():

        resource_paths.append(template_path)


    AVAILABLE_RESOURCE_NAMES = collect_declared_resource_names(resource_paths)


    if template_path.is_file():

        checked_count += 1


    log(
        f"Checking {checked_count} INI/template file(s) and references"
    )


    if template_path.is_file():

        global_strict_level = validate_ini_file(
            template_path
        )


    for path in ini_files:

        validate_ini_file(
            path,
            default_strict_level=global_strict_level
        )


    mod_info_path = ROOT / MOD_INFO_FILE


    if not mod_info_path.exists():

        report_issue(
            mod_info_path,
            0,
            f"{MOD_INFO_FILE} not found",
            "error"
        )

    else:

        validate_ini_file(
            mod_info_path,
            mod_info=True
        )


    log(
        f"Validation finished: {ERROR_COUNT} error(s), {WARNING_COUNT} warning(s)"
    )


    if ERROR_COUNT:

        log(
            "Build aborted due to validation errors",
            "error"
        )

        return False


    log(
        "Validation passed",
        "success"
    )


    return True



def load_build_config():

    info = {}

    path = ROOT / "build.conf"

    log(
        f"Reading file: {path}"
    )

    if not path.exists():

        log(
            "build.conf not found, creating default configuration",
            "warning"
        )

        path.write_text(
            "build_name:template\n"
            "build_version:1\n",
            encoding="utf-8"
        )

        log(
            f"Created default configuration: {path}",
            "success"
        )

    for line in path.read_text(
        encoding="utf-8-sig"
    ).splitlines():

        line = line.strip()

        if not line or line.startswith("#"):

            continue


        if ":" in line or "=" in line:

            if "=" not in line or (":" in line and line.index(":") < line.index("=")):

                key, value = line.split(
                    ":",
                    1
                )

            else:

                key, value = line.split(
                    "=",
                    1
                )

            info[key.strip()] = value.strip()



    if "build_name" not in info:

        log(
            "build_name not found in build.conf",
            "warning"
        )

        info["build_name"] = "template"


    if "build_version" not in info:

        log(
            "build_version not found in build.conf",
            "warning"
        )

        info["build_version"] = "1"



    build_name = info["build_name"]
    build_version = info["build_version"]


    # Characters forbidden or problematic in common file systems
    invalid_chars = '<>:"/\\|?*'


    if any(
        char in build_name
        for char in invalid_chars
    ):

        log(
            f"build_name contains invalid filename characters: {build_name}",
            "warning"
        )


    if any(
        char in build_version
        for char in invalid_chars
    ):

        log(
            f"build_version contains invalid filename characters: {build_version}",
            "warning"
        )


    # Windows reserved device names
    reserved_names = {
        "CON",
        "PRN",
        "AUX",
        "NUL",
        "COM1",
        "COM2",
        "COM3",
        "COM4",
        "COM5",
        "COM6",
        "COM7",
        "COM8",
        "COM9",
        "LPT1",
        "LPT2",
        "LPT3",
        "LPT4",
        "LPT5",
        "LPT6",
        "LPT7",
        "LPT8",
        "LPT9"
    }


    if build_name.upper() in reserved_names:

        log(
            f"build_name is a reserved filename: {build_name}",
            "warning"
        )


    if build_version.upper() in reserved_names:

        log(
            f"build_version is a reserved filename: {build_version}",
            "warning"
        )


    # Windows does not allow filenames ending with
    # a space or a period.
    if build_name.endswith(
        (" ", ".")
    ):

        log(
            f"build_name ends with an invalid character: {build_name}",
            "warning"
        )


    if build_version.endswith(
        (" ", ".")
    ):

        log(
            f"build_version ends with an invalid character: {build_version}",
            "warning"
        )


    log(
        "Loaded build configuration:",
        "success"
    )

    print(info)


    return info




def create_zip(name):

    BUILD_DIR.mkdir(
        exist_ok=True
    )


    rwmod_file = BUILD_DIR / (
        name + ".rwmod"
    )


    log(
        f"Creating package: {rwmod_file}"
    )


    if rwmod_file.exists():

        log(
            "Existing package found, replacing it",
            "warning"
        )

        rwmod_file.unlink()



    with zipfile.ZipFile(
        rwmod_file,
        "w",
        zipfile.ZIP_DEFLATED
    ) as z:


        for item in TARGET_FILES:


            src = ROOT / item


            if not src.exists():

                log(
                    f"Skipped missing file: {item}",
                    "warning"
                )

                continue



            log(
                f"Adding: {item}"
            )



            if src.is_dir():


                for f in src.rglob("*"):


                    if f.is_file():

                        z.write(
                            f,
                            f.relative_to(ROOT)
                        )



            else:


                z.write(
                    src,
                    src.name
                )



    log(
        f"Package created successfully: {rwmod_file}",
        "success"
    )




def main():

    log(
        f"Working directory: {ROOT}"
    )


    try:

        config = load_build_config()

        if not validate_project():

            exit(1)

        filename = (
            config["build_name"]
            +
            "_"
            +
            config["build_version"]
        )


        create_zip(filename)


    except Exception as e:

        log(
            f"Build failed: {e}",
            "error"
        )

        exit(1)



if __name__ == "__main__":

    main()
'''


CLEAN_SCRIPT = r'''#!/usr/bin/env python3

import shutil
from pathlib import Path
from datetime import datetime


ROOT = Path(__file__).parent.resolve()

BUILD_DIR = ROOT / "build"



# ANSI colors

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"



def log(message, level="info"):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    prefix = f"[{timestamp}]"


    if level == "error":

        print(
            f"{RED}{prefix} {message}{RESET}"
        )


    elif level == "success":

        print(
            f"{GREEN}{prefix} {message}{RESET}"
        )


    elif level == "warning":

        print(
            f"{YELLOW}{prefix} {message}{RESET}"
        )


    else:

        print(
            f"{prefix} {message}"
        )



def clean_build():


    log(
        f"Working directory: {ROOT}"
    )


    log(
        f"Checking build directory: {BUILD_DIR}"
    )


    if not BUILD_DIR.exists():


        log(
            "Build directory does not exist",
            "warning"
        )

        return



    try:


        shutil.rmtree(
            BUILD_DIR
        )


        log(
            "Build directory deleted successfully",
            "success"
        )


    except Exception as e:


        log(
            f"Failed to delete build directory: {e}",
            "error"
        )

        raise



def main():


    try:

        clean_build()


    except Exception:

        exit(1)



if __name__ == "__main__":

    main()
'''

BUILD_CONF = r'''build_name:template
build_version:1
'''

MOD_INFO = r'''[mod]
title:template
description:-template
minVersion:1.15

#tags:

#thumbnail:icon.png

#[music]
#sourceFolder:res
#whenUsingUnitsFromThisMod_playExclusively:true
#addToNormalPlaylist:true
'''



def create_directory(name):

    path = ROOT / name


    if path.exists():

        log(
            f"Directory already exists: {name}",
            "warning"
        )

        return


    path.mkdir()


    log(
        f"Created directory: {name}",
        "success"
    )



def create_file(name, content=""):

    path = ROOT / name


    if path.exists():

        log(
            f"File already exists: {name}",
            "warning"
        )

        return


    path.write_text(
        content,
        encoding="utf-8"
    )


    log(
        f"Created file: {name}",
        "success"
    )



def main():

    log(
        f"Working directory: {ROOT}"
    )


    try:


        for directory in DIRECTORIES:

            create_directory(directory)



        for file in EMPTY_FILES:

            create_file(file)



        create_file(
            "build.py",
            BUILD_SCRIPT
        )

        create_file(
            "build.conf",
            BUILD_CONF
        )

        create_file(
            "clean.py",
            CLEAN_SCRIPT
        )


        create_file(
            "mod-info.txt",
            MOD_INFO
        )


        log(
            "Project template creation completed",
            "success"
        )


    except Exception as e:


        log(
            f"Creation failed: {e}",
            "error"
        )


        exit(1)



if __name__ == "__main__":

    main()
