import uiScriptLocale

MAINBOARD_WIDTH = 400
MAINBOARD_HEIGHT = 400

window = {
	"name": "EventInfoWindow",
	"style": ("movable", "float",),

	"x": 0,
	"y": 0,

	"width": MAINBOARD_WIDTH,
	"height": MAINBOARD_HEIGHT,

	"children":
	(
		{
			"name": "EventBoard",
			"type": "board",
			"style": ("attach", "ltr"),
			"x": 0,
			"y": 0,
			"width": MAINBOARD_WIDTH,
			"height": MAINBOARD_HEIGHT,
			"children":
			(
				{
					"name": "EventBoardTitleBar",
					"type": "titlebar",
					"style": ("attach",),
					"x": 6,
					"y": 7,
					"width": MAINBOARD_WIDTH - 13,
					"children":
					(
						{
							"name": "TitleName",
							"type": "text",
							"x": 0,
							"y": -2,
							"text": "Ranking",
							"all_align": "center"
						},
					),
				},

				{
					"name": "RightThinboard",
					"type": "image",
					"x": 10,
					"y": 36,
					"image": "ranking/right_thin.tga",
					"children":
					(
						{
							"name": "RightTitle",
							"type": "image",
							"x": 12,
							"y": 10,
							"image": "ranking/right_title_old.tga",
						},

						{
							"name": "RightMenu",
							"type": "image",
							"x": 12,
							"y": 10 + 23 + 10,
							"image": "ranking/right_list.tga",
						},
					),
				},
			),
		},
	),
}
