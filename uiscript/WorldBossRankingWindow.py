import app
import uiScriptLocale

window = {
	"name" : "WorldBossRankingWindow",

	"x" : SCREEN_WIDTH -210,
	"y" :SCREEN_HEIGHT - 550,

	"style" : ("movable", "float",),

	"width" : 200,
	"height" : 150,

	"children" :
	(
		{
			"name" : "ContentBoard",
			"type" : "thinboard",
			"style": ("attach",),
			"x" : 10,
			"y" : 30,
			"width" : 200,
			"height" : 150,

			"children":
			(
				{
					"name": "TitleRank",
					"type": "text",
					"x": 13,
					"y": 0,
					"text": "|	Rank 	|",
				},
				{
					"name": "TitleName",
					"type": "text",
					"x": 70,
					"y": 0,
					"text": "	Név		|",
				},
				{
					"name": "TitleDamage",
					"type": "text",
					"x": 130,
					"y": 0,
					"text": "	Sebzés	|",
				},
			),
		},
	),
}
