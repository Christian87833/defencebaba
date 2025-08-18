from manim import *
import numpy as np


class Test(Scene):
    def construct(self):
        formlar2_simple = MathTex(r"t_w", color=RED).shift(LEFT * 2).scale(2)
        formlar3_simple = MathTex(r"t_d", color=GREEN).shift(RIGHT *
                                                             2).scale(2)
        self.add(formlar2_simple, formlar3_simple)
        self.pause(3)
        self.play(formlar2_simple.animate.move_to([-4,-3,0]).scale(0.5), formlar3_simple.animate.move_to([-3,-3,0]).scale(0.5))
        header1 = Text("Mit AudioTrack Töne generieren").scale(0.8).move_to([0, 3, 0])
        self.play(Write(header1))
        static = Text("Statischer Modus").scale(0.5).move_to([-4,2.4,0])
        stream = Text("Stream Modus").scale(0.5).move_to([4,2.4,0])
        self.play(Write(stream), Write(static))
        self.play(static.animate.scale(1.5), stream.animate.scale(0.5))
        # Create a row of squares (memory cells)
        num_cells = 8
        squares = VGroup(*[
            Square(side_length=1).set_stroke(WHITE, 2) for _ in range(num_cells)
        ])

        # Arrange them in a row
        squares.arrange(RIGHT, buff=0.1)

        # Add labels (indices) under each cell
        labels = VGroup(*[
            Text(str(i), font_size=24).next_to(squares[i], DOWN, buff=0.2)
            for i in range(num_cells)
        ])

        # Add values inside cells (example values here)
        values = VGroup(*[
            MathTex(
                r"\text{L}_{" + str(i // 2) + "}" if i % 2 == 0 else r"\text{R}_{" + str(i // 2) + "}",
                font_size=42
            ).move_to(squares[i].get_center())
            for i in range(num_cells)
        ])

        buffer_playbacktime = MathTex(r" = t_B = \frac{B}{2\cdot S/s}",
                               font_size=42).move_to([-1, -3, 0])

        buffer_playbacktime_rearranged = MathTex(r" B = t_B \cdot 2 \cdot S/s}",
                                      font_size=42).move_to([-1, -3, 0])
        # Animate drawing
        self.play(Write(buffer_playbacktime))
        self.wait(10)
        self.play(Transform(buffer_playbacktime, buffer_playbacktime_rearranged), run_time=1)
        self.wait(3)
        self.play(Create(squares))
        self.play(Write(labels))
        self.pause(2)
        self.play(Write(values), run_time=2)
        self.wait()

        # "Reader" – small triangle above the first cell
        reader = Triangle().scale(0.3).rotate(PI).set_fill(YELLOW, opacity=1)
        reader.next_to(squares[0], UP, buff=0.2)

        self.play(FadeIn(reader))
        play = Text(".play()").scale(0.5).move_to([3, -3, 0])
        self.play(Write(play))

        # Animate reader moving across the buffer
        for i in range(1, num_cells):
            self.play(reader.animate.next_to(squares[i], UP, buff=0.2), run_time=0.5, rate_func=linear)

        self.pause(3)

        self.play(FadeOut(play, squares, labels, values, reader))
        self.play(static.animate.scale(1/3), stream.animate.scale(3), VGroup(formlar2_simple, formlar3_simple, buffer_playbacktime).animate.shift(
            RIGHT*4))

        self.pause(3)
        squares.shift(DOWN*2).shift(LEFT)
        values.shift(DOWN*2).shift(LEFT)
        reader.next_to(squares[0], UP, buff=0.2)
        self.play(Create(squares), Create(reader))
        self.play(Write(values))

        buffer_full = VGroup(squares, values)

        squares2 = VGroup(*[
            Square(side_length=1).set_stroke(WHITE, 2) for _ in range(num_cells)
        ])

        # Arrange them in a row
        squares2.arrange(RIGHT, buff=0.1)

        # Add values inside cells (example values here)
        values2 = VGroup(*[
            MathTex(
                r"\text{L}_{" + str(4 + (i // 2)) + "}" if i % 2 == 0 else r"\text{R}_{" + str(4 + (i // 2)) + "}",
                font_size=42
            ).move_to(squares2[i].get_center())
            for i in range(num_cells)
        ])

        buffer_full_2 = VGroup(squares2, values2)

        squares3 = VGroup(*[
            Square(side_length=1).set_stroke(WHITE, 2) for _ in range(num_cells)
        ])

        # Arrange them in a row
        squares3.arrange(RIGHT, buff=0.1)

        # Add values inside cells (example values here)
        values3 = VGroup(*[
            MathTex(
                r"\text{L}_{" + str(8 + (i // 2)) + "}" if i % 2 == 0 else r"\text{R}_{" + str(8 + (i // 2)) + "}",
                font_size=42
            ).move_to(squares3[i].get_center())
            for i in range(num_cells)
        ])

        buffer_full_3 = VGroup(squares3, values3)

        squares4 = VGroup(*[
            Square(side_length=1).set_stroke(WHITE, 2) for _ in range(num_cells)
        ])

        # Arrange them in a row
        squares4.arrange(RIGHT, buff=0.1)

        # Add values inside cells (example values here)
        values4 = VGroup(*[
            MathTex(
                r"\text{L}_{" + str(12 + (i // 2)) + "}" if i % 2 == 0 else r"\text{R}_{" + str(12 + (i // 2)) + "}",
                font_size=42
            ).move_to(squares4[i].get_center())
            for i in range(num_cells)
        ])

        buffer_full_4 = VGroup(squares4, values4)

        squares5 = VGroup(*[
            Square(side_length=1)
                          .set_stroke(WHITE, 2)
                          .set_fill(BLUE, opacity=0.5) if i < 4 else Square(side_length=1).set_stroke(WHITE, 2)
            for i in range(num_cells)
        ])

        # Arrange them in a row
        squares5.arrange(RIGHT, buff=0.1)

        # Add values inside cells (example values here)
        values5 = VGroup(*[
            MathTex(
                r"\text{L}_{" + str(16 + (i // 2)) + "}" if i % 2 == 0 else r"\text{R}_{" + str(16 + (i // 2)) + "}",
                font_size=42
            ).move_to(squares5[i].get_center())
            for i in range(num_cells)
        ])

        buffer_full_5 = VGroup(squares5, values5)

        self.play(buffer_full.animate.shift(LEFT*2), run_time=1, rate_func=linear)
        self.play(buffer_full.animate.shift(LEFT * 2), Create(squares2), Write(values2), run_time=1, rate_func=linear)
        self.play(buffer_full.animate.shift(LEFT * 2), buffer_full_2.animate.next_to(squares[5], RIGHT, buff=0.3), run_time=1,
                  rate_func=linear)
        self.play(buffer_full.animate.shift(LEFT * 6), buffer_full_2.animate.shift(LEFT*6), run_time=3, rate_func=linear)
        self.play(buffer_full_2.animate.shift(LEFT * 2), Create(squares3), Write(values3), run_time=1, rate_func=linear)
        self.play(buffer_full_2.animate.shift(LEFT * 2), buffer_full_3.animate.next_to(squares2[5], RIGHT, buff=0.3), run_time=1,
                  rate_func=linear)
        self.play(buffer_full_2.animate.shift(LEFT * 4), buffer_full_3.animate.shift(LEFT*4), run_time=2, rate_func=linear)
        self.play(buffer_full_3.animate.shift(LEFT * 2), Create(squares4), Write(values4), run_time=1, rate_func=linear)


        # Get the group of those squares
        group = VGroup(squares3[6], squares3[7])

        # Create a brace under them
        brace = Brace(group, DOWN, buff=0.2)

        # Add a label to the brace
        brace_label = brace.get_text("tr")

        self.play(GrowFromCenter(brace), Write(brace_label))

        # Get the group of those squares
        group2 = VGroup(squares4[0], squares4[3])

        # Create a brace under them
        brace2 = Brace(group2, UP, buff=0.2)

        # Add a label to the brace
        brace_label2 = brace2.get_text("tb")

        self.play(GrowFromCenter(brace2), Write(brace_label2))

        warten = MathTex(
            r"t_0 + t_w = t_r + t_b",
            font_size=42
        ).move_to([2,-1,0])

        self.play(Write(warten))
        # Color a specific square (say index 3) blue
        self.play(
            squares4[4].animate.set_fill(BLUE, opacity=0.5),
            squares4[5].animate.set_fill(BLUE, opacity=0.5),
            squares4[6].animate.set_fill(BLUE, opacity=0.5),
            squares4[7].animate.set_fill(BLUE, opacity=0.5),
            run_time=1
        )

        self.wait(5)
        self.play(FadeOut(warten, brace, brace2, brace_label, brace_label2))

        self.play(buffer_full_3.animate.shift(LEFT * 2), buffer_full_4.animate.next_to(squares3[5], RIGHT, buff=0.3), run_time=1,
                  rate_func=linear)
        self.play(buffer_full_3.animate.shift(LEFT * 6), buffer_full_4.animate.shift(LEFT * 6), run_time=3, rate_func=linear)

        self.play(buffer_full_4.animate.shift(LEFT * 2), Create(squares5), Write(values5), run_time=1, rate_func=linear)

        self.play(buffer_full_4.animate.shift(LEFT * 2), buffer_full_5.animate.next_to(squares4[5], RIGHT, buff=0.3), run_time=1,
                  rate_func=linear)
        self.play(buffer_full_4.animate.shift(LEFT * 9), buffer_full_5.animate.shift(LEFT * 9), run_time=4.5, rate_func=linear)

        self.pause(3)

        self.play(FadeOut(buffer_full_4, reader))
        self.play(static.animate.scale(2), stream.animate.scale(2/3))

        t_ddd = VGroup(formlar3_simple, buffer_playbacktime)
        self.play(t_ddd.animate.move_to([0,1,0]))

        self.pause(3)

        f2c = formlar2_simple.copy()
        self.play(f2c.animate.move_to([-1,0,0]))
        self.play(formlar2_simple.animate.move_to([3,0,0]))

        aktivesWarten = Text("Aktives Warten bis").next_to(f2c, LEFT)
        scheduling = Text("Scheduling anhand").next_to(formlar2_simple, LEFT)
        self.play(Write(aktivesWarten), Write(scheduling))

