from manim import *
import numpy as np

class Scene7(Scene):
    def construct(self):
        main_title = Text("Common K-means Considerations", font_size=40).to_edge(UP)
        self.play(Write(main_title))
        self.wait(1)

        left_panel = self._create_left_panel()
        right_panel = self._create_right_panel()

        main_vgroup = VGroup(left_panel, right_panel).arrange(RIGHT, buff=1.0)
        main_vgroup.scale(0.9).next_to(main_title, DOWN, buff=0.25)
        
        # --- Animation Sequence ---

        # Animate left panel
        self.play(Write(left_panel[0]), run_time=2)
        self.wait(0.5)
        
        run1_group = left_panel[1][0]
        run2_group = left_panel[1][1]
        
        self.play(
            LaggedStart(
                Create(run1_group.get_submobject_by_type(Rectangle)),
                Write(run1_group.get_submobject_by_type(Text)),
                Create(run2_group.get_submobject_by_type(Rectangle)),
                Write(run2_group.get_submobject_by_type(Text)),
                lag_ratio=0.4
            ),
            run_time=2.5
        )
        self.play(
            FadeIn(run1_group.get_submobject_by_type(VGroup)),
            FadeIn(run2_group.get_submobject_by_type(VGroup)),
            run_time=2
        )
        self.wait(1)

        explanation = Text("Different initializations can lead to local minima.", font_size=24).next_to(left_panel, DOWN, buff=0.3)
        self.play(Write(explanation), run_time=2.5)
        self.wait(2.5)
        self.play(FadeOut(explanation))

        # Animate right panel
        self.play(Write(right_panel[0]), run_time=2)
        self.wait(0.5)

        axes, graph, elbow_dot, elbow_arrow, elbow_label = right_panel[1:]
        
        self.play(Create(axes), run_time=2.5)
        self.play(Create(graph), run_time=2.5)
        self.wait(0.5)
        self.play(GrowFromCenter(elbow_dot), run_time=1)
        self.play(GrowArrow(elbow_arrow), Write(elbow_label), run_time=2)

        self.wait(3)

    def _create_left_panel(self):
        title = Text("Sensitivity to Initialization", font_size=28)
        
        np.random.seed(0)
        cluster1_pts_base = VGroup(*[Dot(radius=0.05) for _ in range(30)]).arrange_in_grid(5, 6, buff=0.1).move_to([-1.2, 0.8, 0]).scatter(0.5)
        cluster2_pts_base = VGroup(*[Dot(radius=0.05) for _ in range(30)]).arrange_in_grid(5, 6, buff=0.1).move_to([1.2, 0.8, 0]).scatter(0.5)
        cluster3_pts_base = VGroup(*[Dot(radius=0.05) for _ in range(30)]).arrange_in_grid(5, 6, buff=0.1).move_to([0, -1.2, 0]).scatter(0.5)
        
        # Run 1: Suboptimal clustering (misclassified points from k=3)
        run1_c1 = cluster1_pts_base.copy().set_color(BLUE)
        run1_c2 = cluster2_pts_base.copy()
        run1_c3 = cluster3_pts_base.copy().set_color(YELLOW)
        for i in range(12):
            run1_c2[i].set_color(BLUE)
        for i in range(12, 30):
            run1_c2[i].set_color(GREEN)
        run1_points = VGroup(run1_c1, run1_c2, run1_c3)
        
        run1_title = Text("Run 1 (Suboptimal)", font_size=24).to_edge(UP, buff=0.2)
        run1_box = Rectangle(width=4.0, height=4.0, color=GRAY)
        run1_group = VGroup(run1_box, run1_title, run1_points)

        # Run 2: Optimal clustering (k=3)
        run2_points = VGroup(
            cluster1_pts_base.copy().set_color(BLUE),
            cluster2_pts_base.copy().set_color(GREEN),
            cluster3_pts_base.copy().set_color(YELLOW)
        )
        run2_title = Text("Run 2 (Optimal)", font_size=24).to_edge(UP, buff=0.2)
        run2_box = Rectangle(width=4.0, height=4.0, color=GRAY)
        run2_group = VGroup(run2_box, run2_title, run2_points)
        
        runs_vgroup = VGroup(run1_group, run2_group).arrange(RIGHT, buff=0.5)
        left_panel = VGroup(title, runs_vgroup).arrange(DOWN, buff=0.3)
        return left_panel

    def _create_right_panel(self):
        title = Text("Choosing k: The Elbow Method", font_size=28)

        axes = Axes(
            x_range=[0, 9, 1], y_range=[0, 12, 2],
            x_length=5, y_length=4,
            axis_config={"color": BLUE, "include_tip": False},
            x_axis_config={"numbers_to_include": range(1, 9)},
            y_axis_config={"numbers_to_include": range(2, 12, 2)}
        ).add_coordinates()
        
        x_label = axes.get_x_axis_label("k", edge=DOWN, direction=DOWN, buff=0.4)
        y_label_text = Text("Sum of Squared Distances", font_size=20)
        y_label = axes.get_y_axis_label(y_label_text, edge=LEFT, direction=LEFT, buff=0.5)
        axes.add(x_label, y_label)

        x_vals = [1, 2, 3, 4, 5, 6, 7, 8]
        y_vals = [11, 6, 3.5, 2.5, 2, 1.8, 1.6, 1.5]
        
        graph = axes.plot_line_graph(
            x_values=x_vals, y_values=y_vals,
            line_color=YELLOW,
            vertex_dot_style=dict(stroke_width=2, fill_color=PURPLE),
            stroke_width=4
        )

        elbow_coord = axes.coords_to_point(3, 3.5)
        elbow_dot = Dot(elbow_coord, color=RED, radius=0.1)
        elbow_arrow = Arrow(start=elbow_coord + UR * 0.7, end=elbow_coord, buff=0.1, color=WHITE)
        elbow_label = Text("Elbow (k=3)", font_size=24).next_to(elbow_arrow.get_start(), UR, buff=0.1)

        right_panel = VGroup(title, axes, graph, elbow_dot, elbow_arrow, elbow_label).arrange(DOWN, buff=0.3)
        return right_panel