import uiScriptLocale

ROOT = "d:/ymir work/ui/minimap/"

window = {
	"name" : "AtlasWindow",
	"style" : ("movable", "animate", "float",),

	"x" : SCREEN_WIDTH - 136 - 256 - 10,
	"y" : 0,

	"width" : 256 + 15,
	"height" : 256 + 38,

	"children" :
	(
		## BOARD
		{
			"name" : "board",
			"type" : "board_with_titlebar",

			"x" : 0,
			"y" : 0,

			"width" : 256 + 15,
			"height" : 256 + 38,

			"title" : uiScriptLocale.ZONE_MAP,
		},
		# MAP INFORMATION RENEWAL
		{
			"name" : "info",
			"type" : "thinboard",

			"x" : 0,
			"y" : 0,

			"width" : 220,
			"height" : 50,

			"children" : 
			(
				{
					"name" : "info_text1",
					"type" : "text",

					"x" : 15,
					"y" : 10,

					"text" : "",
				},
				{
					"name" : "info_text2",
					"type" : "text",

					"x" : 15,
					"y" : 24,

					"text" : "",
				}
			),
		},
	),
}
