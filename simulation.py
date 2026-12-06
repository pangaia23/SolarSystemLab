import turtle
from sun import Sun
from planet import Planet
from solar_system import SolarSystem


class Simulation:
    def __init__(self, solar_system: SolarSystem, width: int, height: int, num_periods: int):
        self.__solar_system = solar_system
        self.__width = width
        self.__height = height
        self.__num_periods = num_periods
        self.__t = turtle.Turtle()
        self.__t.hideturtle()
        self.__screen = turtle.Screen()
        self.__screen.setup(width=self.__width, height=self.__height)
        self.__screen.bgcolor("black")
        self.__t.clear()
        self.__screen.tracer(0)  # Smooth, fast animation

    def run(self):
        self.__solar_system.show_planets()
        for a_move in range(self.__num_periods):
            self.__solar_system.move_planets()
            self.__screen.update()
        self.freeze()

    def freeze(self):
        self.__screen.exitonclick()


if __name__ == '__main__':
    solar_system = SolarSystem()
    simulation = Simulation(solar_system, 1000, 1000, 200000)

    # Create the Sun at the center (0, 0)
    sol = Sun("SOL", 5000, 1000000000000000, 5800, 0, 0)
    solar_system.add_sun(sol)

    # Mercury: Closest to the Sun (distance = 35), fastest orbit
    mercury = Planet(
        name="Mercury",
        radius=25.0,
        mass=5.5,
        distance=35,
        x=0,
        y=35,
        vel_x=43.7,
        vel_y=0.0,
        color="gray"
    )
    solar_system.add_planet(mercury)

    # Venus: Second planet (distance = 55)
    venus = Planet(
        name="Venus",
        radius=45.0,
        mass=81.5,
        distance=55,
        x=0,
        y=55,
        vel_x=34.8,
        vel_y=0.0,
        color="orange"
    )
    solar_system.add_planet(venus)

    # Earth: Third planet (distance = 75)
    earth = Planet(
        name="Earth",
        radius=50.0,
        mass=100.0,
        distance=75,
        x=0,
        y=75,
        vel_x=29.8,
        vel_y=0.0,
        color="blue"
    )
    solar_system.add_planet(earth)

    # Mars: Fourth planet (distance = 115)
    mars = Planet(
        name="Mars",
        radius=35.0,
        mass=10.7,
        distance=115,
        x=0,
        y=115,
        vel_x=24.1,
        vel_y=0.0,
        color="red"
    )
    solar_system.add_planet(mars)

    # Jupiter: Gas giant far out (distance = 220), slowest orbit
    jupiter = Planet(
        name="Jupiter",
        radius=90.0,
        mass=31780.0,
        distance=220,
        x=0,
        y=220,
        vel_x=17.4,
        vel_y=0.0,
        color="tan"
    )
    solar_system.add_planet(jupiter)

    simulation.run()