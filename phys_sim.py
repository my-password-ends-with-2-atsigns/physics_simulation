import arcade, time

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480

k = 16

class Ball:
    def __init__(self, position_x, position_y, radius, color):
        
        self.position_x = position_x
        self.position_y = position_y
        self.radius = radius
        self.color = color
        
    def draw(self):
        
        arcade.draw_rectangle_filled(self.position_x, self.position_y, 5*self.radius, 5*self.radius, self.color)
        arcade.draw_rectangle_filled(self.position_x, self.position_y+20, self.radius, 5*self.radius, self.color)

class Spring:
    def __init__(self, position_x, position_y, width, height, color):
        
        self.position_x = position_x
        self.position_y = position_y
        self.width = width
        self.height = height
        self.color = color
        
        
    def draw(self):
        arcade.draw_rectangle_filled(self.position_x, self.position_y, 5*self.width, 5*self.height, self.color)
        
        
class MyGame(arcade.Window):
    
    def __init__(self, width, height, title):
        
        super().__init__(width, height, title)
        
        arcade.set_background_color(arcade.color.ASH_GREY)
        self.mouse_touching_ball = False
        
        self.ball = Ball(50, 70, 15, arcade.color.AUBURN)
        self.spring = Spring(320, 480, 15, 80, arcade.color.GRAY)
        
        self.physics_engine = None
        self.stretch = 0
        
        self.ruler_sprite = None
        self.ruler_list = None
        self.hanging = False
        
        self.setup()
        
        self.mass = int(input())
        
    def setup(self):
        # Keep player from running through the wall_list layer
        """self.physics_engine = arcade.PhysicsEnginePlatformer(
            self.ball,
            self.spring,
            gravity_constant=9
        )  """    
        
        #self.ruler_sprite = arcade.Sprite() 
        self.ruler_list = arcade.SpriteList()
        
        self.ruler_sprite = arcade.Sprite("rulerr_rotated.png", 0.75)
        self.ruler_sprite.center_x = 400
        self.ruler_sprite.center_y = 240
        print(self.ruler_sprite.texture)
        
        self.ruler_list.append(self.ruler_sprite)
        
        self.ball.change_x = 2
        
    def on_draw(self):
        arcade.start_render()
        self.spring.draw()
        self.ball.draw()
        arcade.draw_rectangle_filled(200, 0, 1000, 50, arcade.color.GREEN)
        self.ruler_list.draw()
        
    def on_mouse_motion(self, x, y, dx, dy):
        if self.mouse_touching_ball:
            self.ball.position_x = x
            self.ball.position_y = y
            
    def on_mouse_press(self, x, y, button, modifiers):
        """Called when the user presses a mouse button."""
        if button == arcade.MOUSE_BUTTON_LEFT:
            print(f"Mouse pressed at ({x}, {y})")
            if abs(x-self.ball.position_x) < 37:
                self.mouse_touching_ball = True
                if self.hanging:
                    for i in range(int(self.stretch/10)):
                        self.ball.position_y += 10
                        self.spring.position_y += 10
                        time.sleep(0.1)      
                    self.hanging = False
                    

    def on_mouse_release(self, x, y, button, modifiers):
        """Called when the user releases a mouse button."""
        if button == arcade.MOUSE_BUTTON_LEFT:
            print(f"Mouse released at ({x}, {y})")
            self.mouse_touching_ball = False
            if x > 280 and x < 360 and y > 200 and y < 360:
                print("yes")
                self.ball.position_x = 320
                self.ball.position_y = 223
                self.stretch = self.mass*9.8/k/1.5
                for i in range(int(self.stretch/10)):
                    self.ball.position_y -= 10
                    self.spring.position_y -= 10
                    time.sleep(0.1)
                self.hanging = True
        
def main():
    window = MyGame(640, 480, "Spring Sim")
    arcade.run()
    
main()