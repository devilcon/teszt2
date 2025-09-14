import localeInfo
import uiScriptlocale

ROOT = "d:/ymir work/ui/minimap/"

ASSETS = "Assets/ui/minimap/{}"
Main_ButtonGroupCounter = 0
def Main_GetButtonGroup(inc = False):
	global Main_ButtonGroupCounter

	if inc:
		Main_ButtonGroupCounter += 1
	return Main_ButtonGroupCounter

def BuildLabel(type, text, ico, lPos = (0, 0)):
	return {
		"name" : "Label_" + type,
		"type" : "image",

		"x" : -lPos[0], "y" : lPos[1],
		"image" : ASSETS.format("bg_{}.png".format(ico)),
		"children" :
		[
			## Append Icon
			{
				"name" : "MaskIco_" + type,
				"type" : "image",

				"x" : -10, "y" : 0,
				"vertical_align" : "center",
				"image" : ASSETS.format("mask_.png"),
				"children" :
				[
					{
						"name" : "Ico_" + type,
						"type" : "image",

						"x" : 0, "y" : 0,
						"horizontal_align" : "center",
						"vertical_align" : "center",
						"image" : ASSETS.format("{}_ico.png".format(ico)),
					},
				],
			},

			## Register Wrapper Content
			{
				"name" : "LabelWrapper_" + type,

				"x" : 22, "y" : 3,
				"width" : lPos[0] - 20, "height" : 22,
				"children" :
				[
					{
						"name" : "LabelContent_" + type,
						"type" : "text",

						"x" : 0, "y" : -3,
						"horizontal_align" : "center",
						"vertical_align" : "center",
						"text_horizontal_align" : "center",
						"text_vertical_align" : "center",
						"text" : text,
					},
				],
			},
		],
	}

window = {
	"name" : "MiniMap",

	"x" : SCREEN_WIDTH - 136,
	"y" : 0,

	"width" : 136,
	"height" : 137,

	"children" :
	(
		BuildLabel("NAME", "-", "map", (132, 20)),
		BuildLabel("BOSS", "0", "boss", (70, 20 + 35)),
		BuildLabel("STONES", "0", "stones", (70, 20 + 35 * 2)),
		## OpenWindow
		{
			"name" : "OpenWindow",
			"type" : "window",

			"x" : 0,
			"y" : 0,

			"width" : 136,
			"height" : 137,

			"children" :
			(
				{
					"name" : "OpenWindowBGI",
					"type" : "image",
					"x" : 0,
					"y" : 0,
					"image" : ROOT + "minimap.sub",
				},
				## MiniMapWindow
				{
					"name" : "MiniMapWindow",
					"type" : "window",

					"x" : 4,
					"y" : 5,

					"width" : 128,
					"height" : 128,
				},
				## ScaleUpButton
				{
					"name" : "ScaleUpButton",
					"type" : "button",

					"x" : 101,
					"y" : 116,

					"default_image" : ROOT + "minimap_scaleup_default.sub",
					"over_image" : ROOT + "minimap_scaleup_over.sub",
					"down_image" : ROOT + "minimap_scaleup_down.sub",
				},
				## ScaleDownButton
				{
					"name" : "ScaleDownButton",
					"type" : "button",

					"x" : 115,
					"y" : 103,

					"default_image" : ROOT + "minimap_scaledown_default.sub",
					"over_image" : ROOT + "minimap_scaledown_over.sub",
					"down_image" : ROOT + "minimap_scaledown_down.sub",
				},
				## MiniMapHideButton
				{
					"name" : "MiniMapHideButton",
					"type" : "button",

					"x" : 111,
					"y" : 6,

					"default_image" : ROOT + "minimap_close_default.sub",
					"over_image" : ROOT + "minimap_close_over.sub",
					"down_image" : ROOT + "minimap_close_down.sub",
				},
				# if app.ENABLE_DUNGEON_INFO_SYSTEM:
				{
					"name" : "DungeonInfoShowButton",
					"type" : "button",
					"x" : 20,
					"y" : 110,
					# "default_image" : ROOT + "dungeon/1.png",
					# "over_image" : ROOT + "dungeon/2.png",
					# "down_image" : ROOT + "dungeon/3.png",
					"default_image" : "d:/ymir work/ui/game/dungeon_info/minimap/" + "minimap_dungeon_info_default.tga",
					"over_image" : "d:/ymir work/ui/game/dungeon_info/minimap/" + "minimap_dungeon_info_over.tga",
					"down_image" : "d:/ymir work/ui/game/dungeon_info/minimap/" + "minimap_dungeon_info_down.tga",
					# "tooltip_text" : localeInfo.MINIMAP_DUNGEON_INFO,
				},
				# if app.ENABLE_ULTIMATE_REGEN:
				{
					"name" : "WbRankShowButton",
					"type" : "button",
					"x" : 45,
					"y" : 120,

					"default_image" : "d:/ymir work/ui/game/dungeon_info/minimap/" + "minimap_dungeon_info_default.tga",
					"over_image" : "d:/ymir work/ui/game/dungeon_info/minimap/" + "minimap_dungeon_info_over.tga",
					"down_image" : "d:/ymir work/ui/game/dungeon_info/minimap/" + "minimap_dungeon_info_down.tga",
				},
				## AtlasShowButton
				{
					"name" : "AtlasShowButton",
					"type" : "button",

					"x" : 12,
					"y" : 12,

					"default_image" : ROOT + "atlas_open_default.sub",
					"over_image" : ROOT + "atlas_open_over.sub",
					"down_image" : ROOT + "atlas_open_down.sub",
				},
				## ServerInfo
				{
					"name" : "ServerInfo",
					"type" : "text",
					
					"text_horizontal_align" : "center",

					"outline" : 1,

					"x" : 70,
					"y" : 140,

					"text" : "",
				},
				## PositionInfo
				{
					"name" : "PositionInfo",
					"type" : "text",
					
					"text_horizontal_align" : "center",

					"outline" : 1,

					"x" : 70,
					"y" : 160,

					"text" : "",
				},
				## FPS
				{
						"name" : "FPSInfo",
						"type" : "text",

						"text_horizontal_align" : "center",   

						"outline" : 1,

						"x" : 70,
						"y" : 176,

						"text" : "",
				},
				## Datetime
				{
					"name" : "Datetime",
					"type" : "text",

					"text_horizontal_align" : "center",

					"outline" : 1,

					"x" : 70,
					"y" : 160,

					"text" : "",
				},
				## ObserverCount
				{
					"name" : "ObserverCount",
					"type" : "text",
					
					"text_horizontal_align" : "center",

					"outline" : 1,

					"x" : 70,
					"y" : 180,

					"text" : "",
				},
			),
		},
		{
			"name" : "CloseWindow",
			"type" : "window",

			"x" : 0,
			"y" : 0,

			"width" : 132,
			"height" : 48,

			"children" :
			(
				## ShowButton
				{
					"name" : "MiniMapShowButton",
					"type" : "button",

					"x" : 100,
					"y" : 4,

					"default_image" : ROOT + "minimap_open_default.sub",
					"over_image" : ROOT + "minimap_open_default.sub",
					"down_image" : ROOT + "minimap_open_default.sub",
				},
			),
		},
	),
}
