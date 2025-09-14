import localeInfo

UI_PATH = 'd:/ymir work/ui/public_wor2/skill_select/'

window = {
	'name': 'SkillSelectWindowNew', 'style': ('float', 'movable',), 'x': 0, 'y': 0, 'width': SCREEN_WIDTH, 'height': SCREEN_HEIGHT,
	'children': (
		{
			'name': 'board', 'type': 'thinboard', 'x': 0, 'y': 0, 'width': SCREEN_WIDTH, 'height': SCREEN_HEIGHT,
			'children': (
				{'name': 'thinboard_0', 'type': 'thinboard_new', 'x': SCREEN_WIDTH/2-250, 'y': SCREEN_HEIGHT/2-250, 'width': 250, 'height': 250,
					'children': (
						{'name': 'title_0', 'type': 'image', 'x': 26, 'y': -28, 'image': UI_PATH+ 'title_bar.sub',
							'children': (
								{'name': 'title_0_value', 'type': 'text', 'x': 198/2, 'y': 7, 'text_horizontal_align': 'center', 'text': 'Razboinic Corporal', 'color': 0xFF00a60a},
							),
						},
						
						#WARRIOR
						{
							'name': 'thinboard_0_image0',
							'type': 'gif_image',
							'x': 2,
							'y': 2,
							# 'image': 'd:/ymir work/ui/skill/warrior_0.gif',
						},

						#ASSASSIN
						{
							'name': 'thinboard_0_image1',
							'type': 'gif_image',
							'x': 2,
							'y': 2,
							# 'image': 'd:/ymir work/ui/skill/ninja_0.gif',
						},

						#SURA
						{
							'name': 'thinboard_0_image2',
							'type': 'gif_image',
							'x': 2,
							'y': 2,
							# 'image': 'd:/ymir work/ui/skill/sura_0.gif',
						},

						#SHAMAN
						{
							'name': 'thinboard_0_image3',
							'type': 'gif_image',
							'x': 2,
							'y': 2,
							# 'image': 'd:/ymir work/ui/skill/shaman_0.gif',
						},


						{'name': 'slot_0_bg_6', 'type': 'grid_table', 'x': 2, 'y': 203, 'start_index': 0, 'x_count': 6, 'y_count': 1, 'x_step': 32, 'y_step': 32, 'x_blank': 8, 'image': 'd:/ymir work/ui/public_wor2/events/slot.sub'},
						{'name': 'slot_0_6', 'type': 'grid_table', 'x': 9, 'y': 210, 'start_index': 0, 'x_count': 6, 'y_count': 1, 'x_step': 32, 'y_step': 32, 'x_blank': 8, 'image': 'd:/ymir work/ui/public/Slot_Base.sub'},

						{'name': 'slot_0_bg_5', 'type': 'grid_table', 'x': 4, 'y': 203, 'start_index': 0, 'x_count': 5, 'y_count': 1, 'x_step': 32, 'y_step': 32, 'x_blank': 17, 'image': 'd:/ymir work/ui/public_wor2/events/slot.sub'},
						{'name': 'slot_0_5', 'type': 'grid_table', 'x': 11, 'y': 210, 'start_index': 0, 'x_count': 5, 'y_count': 1, 'x_step': 32, 'y_step': 32, 'x_blank': 17, 'image': 'd:/ymir work/ui/public/Slot_Base.sub'},
					),
				},

				{'name': 'thinboard_1', 'type': 'thinboard_new', 'x': SCREEN_WIDTH/2+5, 'y': SCREEN_HEIGHT/2-250, 'width': 250, 'height': 250,
					'children': (
						{'name': 'title_1', 'type': 'image', 'x': 26, 'y': -28, 'image': UI_PATH+ 'title_bar.sub',
							'children': (
								{'name': 'title_1_value', 'type': 'text', 'x': 198/2, 'y': 7, 'text_horizontal_align': 'center', 'text': 'Razboinic Mental', 'color': 0xFF00a60a},
							),
						},

						#WARRIOR
						{
							'name': 'thinboard_1_image0',
							'type': 'gif_image',
							'x': 2,
							'y': 2,
							# 'image': 'd:/ymir work/ui/skill/warrior_1.gif',
						},

						#ASSASSIN
						{
							'name': 'thinboard_1_image1',
							'type': 'gif_image',
							'x': 2,
							'y': 2,
							# 'image': 'd:/ymir work/ui/skill/ninja_1.gif',
						},

						#SURA
						{
							'name': 'thinboard_1_image2',
							'type': 'gif_image',
							'x': 2,
							'y': 2,
							# 'image': 'd:/ymir work/ui/skill/sura_1.gif',
						},

						#SHAMAN
						{
							'name': 'thinboard_1_image3',
							'type': 'gif_image',
							'x': 2,
							'y': 2,
							# 'image': 'd:/ymir work/ui/skill/shaman_1.gif',
						},

						{'name': 'slot_1_bg_6', 'type': 'grid_table', 'x': 2, 'y': 203, 'start_index': 0, 'x_count': 6, 'y_count': 1, 'x_step': 32, 'y_step': 32, 'x_blank': 8, 'image': 'd:/ymir work/ui/public_wor2/events/slot.sub'},
						{'name': 'slot_1_6', 'type': 'grid_table', 'x': 9, 'y': 210, 'start_index': 0, 'x_count': 6, 'y_count': 1, 'x_step': 32, 'y_step': 32, 'x_blank': 8, 'image': 'd:/ymir work/ui/public/Slot_Base.sub'},

						{'name': 'slot_1_bg_5', 'type': 'grid_table', 'x': 4, 'y': 203, 'start_index': 0, 'x_count': 5, 'y_count': 1, 'x_step': 32, 'y_step': 32, 'x_blank': 17, 'image': 'd:/ymir work/ui/public_wor2/events/slot.sub'},
						{'name': 'slot_1_5', 'type': 'grid_table', 'x': 11, 'y': 210, 'start_index': 0, 'x_count': 5, 'y_count': 1, 'x_step': 32, 'y_step': 32, 'x_blank': 17, 'image': 'd:/ymir work/ui/public/Slot_Base.sub'},
					),
				},

				{'name': 'thinboard_0_0', 'type': 'thinboard_new', 'x': SCREEN_WIDTH/2-250, 'y': SCREEN_HEIGHT/2, 'width': 250, 'height': 90,
					'children': (
						{'name': 'thinboard_circle0', 'type' : 'thinboard_circle', 'x': 4, 'y': 4, 'width': 242, 'height': 60,
							'children': (
								{'name': 'thinboard_circle0_desc0', 'type': 'text', 'x': 121, 'y': 2, 'text_horizontal_align': 'center', 'text': 'Lupta corp la corp', 'color': 0xFF00a60a},
								{'name': 'thinboard_circle0_desc1', 'type': 'multi_text', 'x': 5, 'y': 15, 'width': 230, 'text': localeInfo.ADVANCE_SKILL_SELECT_WARRIOR_SKILL_IMG_DESC_LEFT},
							),
						},
						{'name': 'confirm_0', 'type': 'button', 'x': 4, 'y': 66, 'default_image': UI_PATH+'buttons/btn_large_confirm_0.png', 'over_image': UI_PATH+'buttons/btn_large_confirm_1.png', 'down_image': UI_PATH+'buttons/btn_large_confirm_0.png'},
					),
				},
				
				{'name': 'thinboard_1_0', 'type': 'thinboard_new', 'x': SCREEN_WIDTH/2+5, 'y': SCREEN_HEIGHT/2, 'width': 250, 'height': 90,
					'children': (
						{'name': 'thinboard_circle1', 'type' : 'thinboard_circle', 'x': 4, 'y': 4, 'width': 242, 'height': 60,
							'children': (
								{'name': 'thinboard_circle1_desc0', 'type': 'text', 'x': 121, 'y': 2, 'text_horizontal_align': 'center', 'text': 'Lupta psihica', 'color': 0xFF00a60a},
								{'name': 'thinboard_circle1_desc1', 'type': 'multi_text', 'x': 5, 'y': 15, 'width': 230, 'text': localeInfo.ADVANCE_SKILL_SELECT_WARRIOR_SKILL_IMG_DESC_RIGHT},							
							),
						},
						{'name': 'confirm_1', 'type': 'button', 'x': 4, 'y': 66, 'default_image': UI_PATH+'buttons/btn_large_confirm_0.png', 'over_image': UI_PATH+'buttons/btn_large_confirm_1.png', 'down_image': UI_PATH+'buttons/btn_large_confirm_0.png'},
					),
				},		
				
			),
		},
	),
}
