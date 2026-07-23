import arcade

arcade.open_window(600, 400, "Vishnu's First Window")
arcade.set_background_color(arcade.color.DARK_BLUE)
arcade.start_render()
arcade.draw_circle_filled(300, 200, 50, arcade.color.YELLOW)
arcade.finish_render()
arcade.run()