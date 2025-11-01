from manim import *

class Scene4(Scene):
    def construct(self):
        # SCENE SETUP
        self.camera.background_color = BLACK

        # Define coordinates and objects
        points_coords = [
            np.array([-2, 1, 0]),
            np.array([-3, -1, 0]),
            np.array([-1, -2, 0]),
            np.array([-4, 0, 0]),
            np.array([-2.5, -2.5, 0])
        ]
        initial_centroid_coord = np.array([-4, 2, 0])

        n = len(points_coords)
        x_coords = [p[0] for p in points_coords]
        y_coords = [p[1] for p in points_coords]
        new_centroid_coord = np.array([sum(x_coords)/n, sum(y_coords)/n, 0])

        # Create mobjects
        plane = NumberPlane(
            x_range=[-8, 8, 1],
            y_range=[-5, 5, 1],
            x_length=15,
            y_length=9,
            background_line_style={
                "stroke_color": GRAY,
                "stroke_width": 2,
                "stroke_opacity": 0.6
            }
        ).set_z_index(-1)

        points = VGroup(*[Dot(coord, color=BLUE) for coord in points_coords])
        centroid = Tex("X", color=BLUE, font_size=72).move_to(initial_centroid_coord)

        # Display initial state
        self.play(Create(plane), Create(points), Write(centroid))
        self.wait(2)

        # --- UPDATE STEP EXPLANATION ---

        # Group for all text elements
        text_group = VGroup().to_corner(UR)

        # General formulas
        formula_title = Text("Update Step: Recompute Centroid", font_size=32)
        formula_x = MathTex(f"x_c^{{\text{{new}}}} = \\frac{{1}}{{n}} \\sum x_i", font_size=40)
        formula_y = MathTex(f"y_c^{{\text{{new}}}} = \\frac{{1}}{{n}} \\sum y_i", font_size=40)
        formulas = VGroup(formula_x, formula_y).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        
        explanation_block = VGroup(formula_title, formulas).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        text_group.add(explanation_block)
        
        self.play(plane.animate.set_opacity(0.2), FadeIn(explanation_block))
        self.wait(2)

        # Specific calculations
        sum_x_str = " + ".join([f"({c})" for c in x_coords])
        sum_y_str = " + ".join([f"({c})" for c in y_coords])
        
        calc_x1 = MathTex(f"x_c^{{\text{{new}}}} = \\frac{{1}}{{{n}}}({sum_x_str})", font_size=40)
        calc_x2 = MathTex(f"x_c^{{\text{{new}}}} = {new_centroid_coord[0]:.2f}", font_size=40)
        
        calc_y1 = MathTex(f"y_c^{{\text{{new}}}} = \\frac{{1}}{{{n}}}({sum_y_str})", font_size=40)
        calc_y2 = MathTex(f"y_c^{{\text{{new}}}} = {new_centroid_coord[1]:.2f}", font_size=40)

        calculation_block = VGroup(calc_x1, calc_y1).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        calculation_block.next_to(explanation_block, DOWN, buff=0.5, aligned_edge=LEFT)
        text_group.add(calculation_block)
        
        # Animate calculation for x
        self.play(Write(calc_x1, run_time=2))
        self.wait(1.5)
        self.play(Transform(calc_x1, calc_x2.move_to(calc_x1, aligned_edge=LEFT)))
        self.wait(1.5)

        # Animate calculation for y
        self.play(Write(calc_y1, run_time=2))
        self.wait(1.5)
        self.play(Transform(calc_y1, calc_y2.move_to(calc_y1, aligned_edge=LEFT)))
        self.wait(1.5)

        # --- ANIMATE CENTROID MOVEMENT ---
        new_pos_label = Dot(new_centroid_coord, color=YELLOW, radius=0.1)
        movement_arrow = Arrow(
            start=centroid.get_center(),
            end=new_centroid_coord,
            buff=0.2,
            color=YELLOW
        )

        self.play(FadeIn(new_pos_label))
        self.play(GrowArrow(movement_arrow))
        self.wait(1)

        self.play(
            centroid.animate.move_to(new_centroid_coord),
            run_time=3
        )
        self.play(
            FadeOut(movement_arrow),
            FadeOut(new_pos_label)
        )

        self.wait(2)