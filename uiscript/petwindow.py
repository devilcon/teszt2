import uiScriptLocale
import item

SIZE_X = 255
SIZE_Y = 360

WIDTH = (SCREEN_WIDTH/2) - (SIZE_X/2)
HEIGHT = (SCREEN_HEIGHT/2) - (SIZE_Y/2)

window = {
	"name" : "UiPetWindow",
	"style" : ("movable", "float", "animate", ),
	
	"x" : WIDTH,
	"y" : HEIGHT,	

	"width" : SIZE_X,
	"height" : SIZE_Y,
	
	"children" :
	(

		{
			"name" : "Board",
			"type" : "thinboard",
			"style" : ("attach",),

			"x" : 0,
			"y" : 0,
			
			"width" : SIZE_X,
			"height" : SIZE_Y,

			"children" :
			(
				## Title Bar
				{
					"name" : "TitleBar",
					"type" : "titlebar",
					
					"style" : ("attach",),

					"x" : 6, 
					"y" : 7, 
					
					"width" : SIZE_X - 13,
					
					"children" :
					(
						{
							"name" : "TitleName",
							"type" : "text",
							
							"text" : uiScriptLocale.NEW_PET_SYSTEM_00,
							
							"horizontal_align" : "center",
							"text_horizontal_align" : "center",
							
							"x" : 0,
							"y" : 3,
						},
					),
				},
				
				## Top frame
				{
					"name" : "TopFrame",
					"type" : "image",
					
					"x" : 10,
					"y" : 33,
					
					"image" : "d:/ymir work/ui/pet_gui/window_top_background.png",
					
					"children" :
					(
						{
							"name" : "NameSlot",
							"type" : "image",
							
							"x" : 48,
							"y" : 21,
							
							"image" : "d:/ymir work/ui/pet_gui/small_slot.tga",
							
							"children" :
							(
								{
									"name" : "NameValue",
									"type" : "text",
									
									"text" : "test",
									
									"x" : 0,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
						{
							"name" : "PetImage",
							"type" : "image",
							
							"x" : 5,
							"y" : 1,
							
							"image" : "d:/ymir work/ui/pet/pet_incu_slot_001.png",
						},
						{
							"name" : "LevelSlot",
							"type" : "image",
							
							"x" : 141,
							"y" : 21,
							
							"image" : "d:/ymir work/ui/pet_gui/small_slot.tga",
							
							"children" :
							(
								{
									"name" : "LevelValue",
									"type" : "text",
									
									"text" : "1 / 60",
									
									"x" : 0,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
					),
				},
				## Mid frame 2
				{
					"name" : "MidFrame2",
					"type" : "image",
					
					"x" : 10,
					"y" : 123,
					
					"image" : "d:/ymir work/ui/pet_gui/window_mid_background3.png",

					"children" :
					(
						#BonusFrame
						{
							"name" : "BonusFrame",
							"type" : "expanded_image",
							
							"x" : 10,
							"y" : 6,
							
							"image" : "d:/ymir work/ui/pet_gui/frame.png",

							"children" :
							(
								{
									"name" : "BonusFrameText",
									"type" : "text",
									
									"text" : "Életerõ",
									
									"x" : 3,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
						#BonusFrame2
						{
							"name" : "BonusFrame2",
							"type" : "expanded_image",
							
							"x" : 10,
							"y" : 27,
							
							"image" : "d:/ymir work/ui/pet_gui/frame.png",

							"children" :
							(
								{
									"name" : "BonusFrameText2",
									"type" : "text",
									
									"text" : "Támadás",
									
									"x" : 3,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
						#BonusFrame3
						{
							"name" : "BonusFrame3",
							"type" : "expanded_image",
							
							"x" : 10,
							"y" : 47,
							
							"image" : "d:/ymir work/ui/pet_gui/frame.png",

							"children" :
							(
								{
									"name" : "BonusFrameText3",
									"type" : "text",
									
									"text" : "Védelem",
									
									"x" : 3,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
						#BonusImage
						{
							"name" : "BonusImage",
							"type" : "expanded_image",
							
							"x" : 100,
							"y" : 5,
							
							"image" : "d:/ymir work/ui/pet_gui/small_slot.tga",

							"rect" : (0.0, 0.0, float(-0.6), float(0)),

							"children" :
							(
								{
									"name" : "BonusText",
									"type" : "text",
									
									"text" : "0",
									
									"x" : -27,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
						#BonusImage2
						{
							"name" : "BonusImage2",
							"type" : "expanded_image",
							
							"x" : 100,
							"y" : 25,
							
							"image" : "d:/ymir work/ui/pet_gui/small_slot.tga",

							"rect" : (0.0, 0.0, float(-0.6), float(0)),

							"children" :
							(
								{
									"name" : "BonusText2",
									"type" : "text",
									
									"text" : "0",
									
									"x" : -27,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
						#BonusImage3
						{
							"name" : "BonusImage3",
							"type" : "expanded_image",
							
							"x" : 100,
							"y" : 45,
							
							"image" : "d:/ymir work/ui/pet_gui/small_slot.tga",

							"rect" : (0.0, 0.0, float(-0.6), float(0)),

							"children" :
							(
								{
									"name" : "BonusText3",
									"type" : "text",
									
									"text" : "0",
									
									"x" : -27,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
						#BonusPer
						{
							"name" : "BonusPer",
							"type" : "expanded_image",
							
							"x" : 150,
							"y" : 5,
							
							"image" : "d:/ymir work/ui/pet_gui/small_slot.tga",

							"rect" : (0.0, 0.0, float(-0.3), float(0)),

							"children" :
							(
								{
									"name" : "BonusPerText",
									"type" : "text",
									
									"text" : "0",
									
									"x" : -15,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
						#BonusPer
						{
							"name" : "BonusPer1",
							"type" : "expanded_image",
							
							"x" : 150,
							"y" : 25,
							
							"image" : "d:/ymir work/ui/pet_gui/small_slot.tga",

							"rect" : (0.0, 0.0, float(-0.3), float(0)),

							"children" :
							(
								{
									"name" : "BonusPerText1",
									"type" : "text",
									
									"text" : "0",
									
									"x" : -15,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
						#BonusPer2
						{
							"name" : "BonusPer2",
							"type" : "expanded_image",
							
							"x" : 150,
							"y" : 45,
							
							"image" : "d:/ymir work/ui/pet_gui/small_slot.tga",

							"rect" : (0.0, 0.0, float(-0.3), float(0)),

							"children" :
							(
								{
									"name" : "BonusPerText2",
									"type" : "text",
									
									"text" : "0",
									
									"x" : -15,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},

					),
				},

				## Mid frame
				{
					"name" : "MidFrame",
					"type" : "image",
					
					"x" : 10,
					"y" : 78,
					
					"image" : "d:/ymir work/ui/pet_gui/window_mid_background.png",
					
					"children" :
					(
						{
							"name" : "PercentSlot",
							"type" : "image",
							
							"x" : 3,
							"y" : 21,
							
							"image" : "d:/ymir work/ui/pet_gui/small_slot.tga",
							
							"children" :
							(
								{
									"name" : "PercentValue",
									"type" : "text",
									
									"text" : "0%",
									
									"x" : 0,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
						{
							"name" : "ExperienceSlot",
							"type" : "image",
							
							"x" : 96,
							"y" : 2,
							
							"image" : "d:/ymir work/ui/pet_gui/big_slot.tga",
							
							"children" :
							(
								{
									"name" : "ExperienceValue",
									"type" : "text",
									
									"text" : "0",
									
									"x" : 0,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
						
						{
							"name" : "RequiredExperienceSlot",
							"type" : "image",
							
							"x" : 96,
							"y" : 22,
							
							"image" : "d:/ymir work/ui/pet_gui/big_slot.tga",
							
							"children" :
							(
								{
									"name" : "RequiredExperienceValue",
									"type" : "text",
									
									"text" : "0",
									
									"x" : 0,
									"y" : -1,
									
									"r" : 1.0,
									"g" : 1.0,
									"b" : 1.0,
									"a" : 1.0,
									
									"all_align" : "center",
								},
							),
						},
					),
				},
				
				## Eq frame
				{
					"name" : "EqFrame",
					"type" : "image",
					
					"x" : 10,
					"y" : 200,
					
					"image" : "d:/ymir work/ui/pet_gui/window_eq_background.png",
					
					"children" :
					(
						{
							"name" : "SlotsBase",
							"type" : "slot",
							
							"x" : 115,
							"y" : 5,
							
							"width" : 106,
							"height" : 42,
							
							"slot" : (
									{ "index" : item.EQUIPMENT_PET_EXP, "x": 0, "y": 0, "width": 32, "height": 32 },
									{ "index" : item.EQUIPMENT_PET_SKIN, "x": 37, "y": 0, "width": 32, "height": 32 },
									{ "index" : item.EQUIPMENT_PET_BELT, "x": 74, "y": 0, "width": 32, "height": 32 },
							),
						},
					),
				},
				
				## Skill frame
				{
					"name" : "SkillFrame",
					"type" : "image",
					
					"x" : 7,
					"y" : 245,
					
					"image" : "d:/ymir work/ui/pet_gui/skill_title_frame.tga",
					
					"children" :
					(
						{
							"name" : "SkillFrameText",
							"type" : "text",
							
							"text" : "",
							
							"x" : 0,
							"y" : -1,
							
							"r" : 0.952,
							"g" : 0.858,
							"b" : 0.780,
							"a" : 1.0,
							
							"all_align" : "center",
						},
					),
				},
				
				## Skill Slots Base
				{
					"name" : "SkillSlots",
					"type" : "slot",
					
					"x" : 31,
					"y" : 270,
					
					"width" : 192,
					"height" : 73,
					
					"slot" : (
							{ "index" : 0, "x" : 0, "y" : 0, "width": 32, "height": 32 },
							{ "index" : 1, "x" : 40, "y" : 0, "width": 32, "height": 32 },
							{ "index" : 2, "x" : 80, "y" : 0, "width": 32, "height": 32 },
							{ "index" : 3, "x" : 120, "y" : 0, "width": 32, "height": 32 },
							{ "index" : 4, "x" : 160, "y" : 0, "width": 32, "height": 32 },
							
							{ "index" : 5, "x" : 0, "y" : 41, "width": 32, "height": 32 },
							{ "index" : 6, "x" : 40, "y" : 41, "width": 32, "height": 32 },
							{ "index" : 7, "x" : 80, "y" : 41, "width": 32, "height": 32 },
							{ "index" : 8, "x" : 120, "y" : 41, "width": 32, "height": 32 },
							{ "index" : 9, "x" : 160, "y" : 41, "width": 32, "height": 32 },
					),
				},
			),
		},
	),
}