controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    projectile2 = sprites.createProjectileFromSprite(img`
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
        `, mySprite, 0, -70)
    projectile2.startEffect(effects.fire)
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Enemy, function (sprite2, otherSprite2) {
    info.changeLifeBy(-1)
    otherSprite2.destroy()
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Enemy, function (sprite, otherSprite) {
    sprite.destroy()
    otherSprite.destroy()
    info.changeScoreBy(1)
})
let projectile: Sprite = null
let projectile2: Sprite = null
let mySprite: Sprite = null
mySprite = sprites.create(img`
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
    `, SpriteKind.Player)
controller.moveSprite(mySprite)
mySprite.setStayInScreen(true)
effects.starField.startScreenEffect()
info.setLife(3)
game.onUpdateInterval(1000, function () {
    projectile = sprites.createProjectileFromSide(img`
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
        `, 0, 50)
    projectile.setPosition(randint(0, 160), 0)
    projectile.setKind(SpriteKind.Enemy)
})
