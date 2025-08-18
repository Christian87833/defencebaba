from manim import *
import numpy as np


class Test(Scene):
    def construct(self):
        grid = NumberPlane(
            x_range=[-6, 6, 1],  # min, max, step
            y_range=[-4, 4, 1],
            axis_config={"color": GREY},
            background_line_style={
                "stroke_color": BLUE_E,
                "stroke_width": 1,
                "stroke_opacity": 0.4
            }
        )
        self.add(grid)

        c = Circle(2, color = RED, fill_opacity=0.1)
        self.play(DrawBorderThenFill(c), run_time=0.5)

        shaft = Line([0, 0, 0], [0, 2.5, 0], color=YELLOW)
        tip = ArrowTriangleFilledTip(color=YELLOW).scale(1).move_to([0, 2.5,
                                                                     0]).rotate(
            -PI / 2)
        x_label = MathTex("0^{\circ}", color=YELLOW).shift(UP * 3).shift(RIGHT *
                                                                    0.5)
        self.play(Create(shaft))
        self.play(Create(tip))
        self.play(Create(x_label))

        self.wait(2)

        pedal = Circle(0.1, color=YELLOW, fill_opacity=1).move_to([0,2,0])
        self.add(pedal)

        # Keep track of elapsed time
        elapsed = 0
        radius = 2

        def update_pedal(mob, dt):
            nonlocal elapsed
            elapsed += dt
            # Fraction of orbit completed (1 full rotation in 3 seconds)
            fraction = (elapsed / 3) % 1
            angle = TAU * fraction  # TAU = 2π radians

            # Update position
            x = radius * np.sin(angle)
            y = radius * np.cos(angle)
            mob.move_to([x, y, 0])

        pedal.add_updater(update_pedal)

        counter = Integer(0, color=YELLOW).scale(1.5).move_to([3,1,0])

        self.add(counter)

        degree_symbol = MathTex("^\circ", color=YELLOW).scale(1.5)
        degree_symbol.next_to([3.9,1.3,0], RIGHT, buff=0.1)
        self.add(degree_symbol)

        # Update function to increment each frame
        def update_counter(mob, dt):
            # How fast to count
            speed = 360 / 3  # degrees per second (3s total)
            new_val = mob.get_value() + speed * dt
            mob.set_value(min(int(new_val), 360))

        # Attach the updater
        counter.add_updater(update_counter)


        self.wait(3)
        pedal.remove_updater(update_pedal)
        self.wait(3)

        self.remove(pedal)
        self.remove(counter)
        self.remove(degree_symbol)

        self.wait(2)

        a = Arc(2.2, TAU * 1/4, -TAU * 1/2, color=BLUE, stroke_width=15)
        self.play(Create(a), run_time=3)

        scene = VGroup(c, a)

        self.play(FadeOut(grid, shaft, tip, x_label), run_time=2)
        self.wait(2)
        self.play(scene.animate.shift(LEFT*4), run_time=2)

        start_winkel = MathTex(r"\text{Startwinkel:} \quad 0^{\circ}",
                               font_size=42).move_to([2,2,0])
        end_winkel = MathTex(r"\text{Endwinkel:} \quad 180^{\circ}",
                             font_size=42).move_to([2,1,0])


        self.add(start_winkel, end_winkel)

        self.wait(2)

        def update_pedal(mob, dt):
            nonlocal elapsed
            elapsed += dt
            # Fraction of orbit completed (1 full rotation in 3 seconds)
            fraction = (elapsed / 3) % 1
            angle = TAU * fraction  # TAU = 2π radians

            # Update position
            x = radius * np.sin(angle) - 4
            y = radius * np.cos(angle)
            mob.move_to([x, y, 0])

        self.add(pedal)
        pedal.add_updater(update_pedal)

        # Parameters
        straight_length = 1.5
        sine_length = 1.5
        sine_freq = 8
        speed = 1
        x_offset = -6  # shift line right/left
        y_offset = -2.9  # shift line down

        # Piecewise function for y(x)
        def wave_function(x):
            section = int(x // straight_length)
            if section % 2 == 0:
                local_x = x % straight_length
                return 0.2 * np.sin(
                    sine_freq * local_x * TAU / sine_length) + y_offset
            else:
                return 0 + y_offset


        # Function for ParametricFunction with x offset
        def func(t):
            return np.array([t + x_offset, wave_function(t), 0])

        total_length = 12
        partial_curve = VMobject(color=YELLOW)
        partial_curve.set_points_as_corners([func(0)])

        self.add(partial_curve)

        def update_curve(curve, dt):
            if not hasattr(curve, "progress"):
                curve.progress = 0
            curve.progress += speed * dt
            if curve.progress > total_length:
                curve.progress = total_length

            new_points = [func(t) for t in np.linspace(0, curve.progress,
                                                       int(curve.progress *
                                                           60) + 1)]
            curve.set_points_as_corners(new_points)

        partial_curve.add_updater(update_curve)
        self.wait(total_length / speed)
        pedal.remove_updater(update_pedal)

        self.play(FadeOut(start_winkel, end_winkel))
        self.wait(1)
        # Your bullet text
        items = [
            "Wann startet der Ton?",
            "Wie lange spielt der Ton?",
        ]

        # Create Text objects with bullets
        bullet_points = VGroup(
            *[
                MarkupText(f"• {line}", font_size=25, color=WHITE)
                for line in items
            ]
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)

        # Position list
        bullet_points.to_edge(RIGHT)

        header0 = Text("Was für Informationen sind nötig für die "
                       "Tongenerierung?").scale(
            0.6).move_to([0,
                                                                      3, 0])
        self.play(Write(header0))
        self.play(FadeIn(bullet_points, shift=LEFT))

        self.wait(4)

        self.play(FadeOut(a, partial_curve, bullet_points, header0),
                  run_time=1)

        self.wait(3)

        header1 = Text("Pedalposition bestimmen").scale(0.8).move_to([2,
                                                                         3,0])
        self.play(Write(header1))

        sensor = Circle(0.1, color=YELLOW, fill_opacity=1).move_to([-1.5,
                                                                      0,0])

        sensor_label = Text("Reed-Sensor").scale(0.5).next_to(sensor, RIGHT)
        self.play(Create(sensor), Write(sensor_label))

        self.wait(3)

        # Updater with custom timing
        def blink_updater(mob, dt):
            if not hasattr(mob, "elapsed"):
                mob.elapsed = 0
            if not hasattr(mob, "last_blink_time"):
                mob.last_blink_time = -999  # way in the past

            mob.elapsed += dt
            blink_duration = 0.1
            first_blink_delay = 0.75
            blink_interval = 3.0

            # Determine if we should trigger a blink
            should_blink = False
            if mob.last_blink_time < 0 and mob.elapsed >= first_blink_delay:
                should_blink = True
            elif mob.elapsed >= first_blink_delay and \
                    mob.elapsed - mob.last_blink_time >= blink_interval:
                should_blink = True

            # Trigger blink
            if should_blink:
                mob.last_blink_time = mob.elapsed

            # Set color based on whether we're in a blink
            if 0 <= mob.elapsed - mob.last_blink_time <= blink_duration:
                mob.set_fill(GREEN)  # blink color
                mob.set_stroke(GREEN)
            else:
                mob.set_fill(YELLOW)  # normal color
                mob.set_stroke(YELLOW)  # normal color

        sensor.add_updater(blink_updater)
        pedal.add_updater(update_pedal)

        # ----- CONFIG -----
        total_time = 9  # seconds total runtime
        pulse_width = 0.2  # width of pulse in x units
        pulse_height = 0.7  # height of pulse
        segment_width = 0.2  # each high/low segment length
        speed = 1.0  # x-units per second
        first_pulse_delay = 0.75  # s after start for first pulse
        pulse_interval = 3.0  # s between pulses

        # Positioning
        x_offset = -5.0  # starting x position of the line
        y_offset = -3.0  # vertical position of the line

        # ----- WAVEFORM FUNCTION -----
        def get_line(x_end):
            x = np.linspace(0, x_end, 1000)
            y = np.zeros_like(x)

            # Compute start positions for all pulses in space coords
            pulse_starts = []
            t = first_pulse_delay
            while t * speed <= x_end:
                pulse_starts.append(t * speed)
                t += pulse_interval

            # Add square-wave shape for pulses
            for start_x in pulse_starts:
                end_x = start_x + pulse_width
                for i, xv in enumerate(x):
                    if start_x <= xv <= end_x:
                        if int((xv - start_x) / segment_width) % 2 == 0:
                            y[i] = pulse_height
                        else:
                            y[i] = -pulse_height

            # Apply offsets here
            return VMobject().set_points_as_corners(
                [np.array([xi + x_offset, yi + y_offset, 0]) for xi, yi in
                 zip(x, y)]
            )

        # Create initial empty line
        line = get_line(0)
        line.set_stroke(YELLOW, 3)
        self.add(line)

        # Updater for drawing the line
        def update_line(mob, dt):
            if not hasattr(mob, "elapsed"):
                mob.elapsed = 0
            mob.elapsed += dt
            x_end = mob.elapsed * speed
            new_line = get_line(x_end)
            mob.become(new_line)

        line.add_updater(update_line)

        self.wait(total_time)

        line.remove_updater(update_line)
        pedal.remove_updater(update_pedal)
        sensor.remove_updater(blink_updater)

        self.play(FadeOut(c, pedal, sensor, sensor_label), run_time=1)

        start_t0 = [-4.2, -1.5, 0]
        end_t0 = [-4.2, -2.5, 0]

        t_0 = Arrow(start_t0, end_t0, color=YELLOW)

        start_t1 = [-1.2, -1.5, 0]
        end_t1 = [-1.2, -2.5, 0]

        t_1 = Arrow(start_t1, end_t1, color=YELLOW)

        t_0_lable = MathTex("t_{n-1}", color=YELLOW).next_to(t_0).shift(UL*0.5)
        t_1_lable = MathTex("t_{n}", color=YELLOW).next_to(t_1).shift(UL*0.5)

        self.play(Create(t_0), Create(t_1),  Create(t_0_lable),  Create(t_1_lable))
        self.wait(1)  # run for 10 seconds
        formlar1 = MathTex(r"v = \frac{t_n - t_{n-1}}{360}", color=YELLOW)
        self.play(Write(formlar1))
        self.wait(3)
        scene2 = VGroup(t_0, t_1, t_1_lable, t_0_lable, line)
        self.play(scene2.animate.shift(RIGHT*4), formlar1.animate.shift(
            RIGHT*5).shift(DOWN*1.5))

        self.play(FadeIn(c), FadeIn(a), FadeIn(sensor), FadeOut(header1))

        formlar4 = MathTex(r"\Delta_{\mathrm{cw}}(\alpha, \beta}) = (\beta - "
                           r"\alpha + 360) \mathrm{ mod } 360",
                           color=WHITE).shift(RIGHT * 3).shift(UP*3)
        self.play(Write(formlar4))

        self.wait(3)
        a1 = Arc(2.5, TAU, -TAU * 3 / 4, color=RED, stroke_width=15).shift(
            [-4,0,0])
        self.play(Create(a1), run_time=3)

        formlar2 = MathTex(r"t_w = \Delta_{\mathrm{cw}}(\mathrm{"
                           r"Sensor}, "
                           r"\mathrm{Sw}) \cdot v",
                           color=RED).shift(UP*1.5).shift(RIGHT*3)
        self.play(Write(formlar2))

        self.wait(3)

        a2 = Arc(2.2, TAU*1/4, -TAU * 1 / 2, color=GREEN,
                 stroke_width=15).shift(
            [-4, 0, 0])
        self.play(Create(a2), run_time=3)

        formlar3 = MathTex(r"t_d = \Delta_{\mathrm{cw}}(\mathrm{"
                           r"Sw}, "
                           r"\mathrm{Ew}) \cdot v",
                           color=GREEN).shift(RIGHT * 3)
        self.play(Write(formlar3))

        self.wait(3)

        self.play(FadeOut(scene2), FadeOut(formlar1),
                  FadeOut(formlar4), FadeOut(sensor),
                  FadeOut(c), FadeOut(a),
                  FadeOut(a1), FadeOut(a2))

        self.wait(3)

        formlar2_simple = MathTex(r"t_w", color=RED).shift(LEFT * 2).scale(2)
        formlar3_simple = MathTex(r"t_d", color=GREEN).shift(RIGHT *
                                                             2).scale(2)
        self.play(Transform(formlar3, formlar3_simple),
                  Transform(formlar2, formlar2_simple))

        self.wait(3)
