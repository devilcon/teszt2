import app
import uiScriptLocale

window = {
	"name": "PetExpWindow",
	"style": ("movable", "float",),

	"x": 20,
	"y": 300,

	"width": 125,
	"height": 55,

	"children":
	(
		{
			"name": "Board",
			"type": "thinboard",
			"style": ("attach",),

			"x": 0,
			"y": 0,
			
			"width": 125,
			"height": 55,
			
			"children":
			(
				{
					"name": "MiniTitle",
					"type": "text",
					"x": 60,
					"y": 0,
					"text": "Kisállat",
				},
				{
					"name": "LevelText",
					"type": "text",
					"x": 50,
					"y": 17,
					"text": "Szint: 0",
				},
				{
					"name": "PrecentText",
					"type": "text",
					"x": 100,
					"y": 17,
					"text": "0%",
				},
				## Itt az új konténer
				{
					"name": "GaugeBoard",
					"type": "window",

					"x": 46,
					"y": 35,

					"width": 55,
					"height": 13,

					"children":
					(
						{
							"name": "Gauge1",
							"type": "expanded_image",
							"x": 0,
							"y": 0,
							"image": "d:/ymir work/ui/pet_gui/exp_gomb.png",
						},
						{
							"name": "Gauge2",
							"type": "expanded_image",
							"x": 17,
							"y": 0,
							"image": "d:/ymir work/ui/pet_gui/exp_gomb.png",
						},
						{
							"name": "Gauge3",
							"type": "expanded_image",
							"x": 34,
							"y": 0,
							"image": "d:/ymir work/ui/pet_gui/exp_gomb.png",
						},
						{
							"name": "Gauge4",
							"type": "expanded_image",
							"x": 51,
							"y": 0,
							"image": "d:/ymir work/ui/pet_gui/exp_gomb.png",
						},
					),
				},
				{
					"name": "PetPic",
					"type": "image",
					"x": 6,
					"y": 7,
					"image": "d:/ymir work/ui/pet/pet_incu_slot_001.png",
				},
			),
		},
	),
}