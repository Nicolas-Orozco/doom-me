import vizdoom as vzd

game = vzd.DoomGame()

game.set_doom_game_path("wads/doom2.wad")
game.set_doom_map("map01")
game.set_screen_resolution(vzd.ScreenResolution.RES_640X480)
game.set_window_visible(True)
game.set_mode(vzd.Mode.SPECTATOR)

game.init()
game.new_episode()

while not game.is_episode_finished():
    game.advance_action()

game.close()