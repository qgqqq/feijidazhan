def on_a_pressed():
    global projectile2
    projectile2 = sprites.create_projectile_from_sprite(img("""
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . 9 . . . . . . . .
            . . . . . . . 9 . . . . . . . .
            . . . . . . 9 9 9 . . . . . . .
            . . . . . 9 9 9 9 9 . . . . . .
            . . . . . 9 9 9 9 9 . . . . . .
            . . . . . 9 9 9 9 9 . . . . . .
            . . . . . . 9 9 9 . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            """),
        mySprite,
        0,
        -70)
    projectile2.start_effect(effects.fire)
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_on_overlap(sprite, otherSprite):
    sprite.destroy()
    otherSprite.destroy()
    info.change_score_by(1)
sprites.on_overlap(SpriteKind.projectile, SpriteKind.enemy, on_on_overlap)

def on_on_overlap2(sprite2, otherSprite2):
    info.change_life_by(-1)
    otherSprite2.destroy()
sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap2)

projectile: Sprite = None
projectile2: Sprite = None
mySprite: Sprite = None
mySprite = sprites.create(img("""
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . 5 . . . . . . . .
        . . . . . . 9 9 9 . . . . . . .
        . . . . . 9 9 5 9 9 . . . . . .
        . . . . 9 9 9 9 9 9 9 . . . . .
        . . . . 9 9 9 5 9 9 9 . . . . .
        . . . 9 9 9 9 5 9 9 9 9 . . . .
        . . . 9 9 5 9 5 9 5 9 9 . . . .
        . . 9 9 9 9 9 5 9 9 9 9 9 9 . .
        . . 9 9 9 9 9 5 9 9 9 9 9 9 . .
        . 9 9 9 5 5 5 5 5 5 5 9 9 9 . .
        . 9 9 9 9 9 9 9 9 9 9 9 9 9 9 .
        9 9 9 5 5 5 9 9 9 5 5 5 9 9 9 9
        9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
        . . . . . . . . . . . . . . . .
        """),
    SpriteKind.player)
controller.move_sprite(mySprite)
mySprite.set_stay_in_screen(True)
effects.star_field.start_screen_effect()
info.set_life(3)

def on_update_interval():
    global projectile
    projectile = sprites.create_projectile_from_side(img("""
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . 2 2 2 2 2 2 2 2 2 2 2 2 2 2 .
            . . 2 2 2 2 2 2 2 2 2 2 2 2 . .
            . . . 2 2 2 5 5 5 2 2 2 2 . . .
            . . . 2 2 5 2 5 2 5 2 2 . . . .
            . . . . 2 2 2 5 2 2 2 . . . . .
            . . . . . 2 2 5 2 2 2 . . . . .
            . . . . . 2 2 2 2 2 . . . . . .
            . . . . . . 2 2 2 . . . . . . .
            . . . . . . . 2 . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            """),
        0,
        50)
    projectile.set_position(randint(0, 160), 0)
    projectile.set_kind(SpriteKind.enemy)
game.on_update_interval(1000, on_update_interval)

