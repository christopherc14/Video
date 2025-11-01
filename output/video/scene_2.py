from manim import *

class Scene2(Scene):
    def construct(self):
        # Part 1: Introduce k
        k_text_part1 = Text("First, choose the number of clusters k.", font_size=36)
        k_text_part2 = Text("In this example, k = 3.", font_size=36)
        k_text_group = VGroup(k_text_part1, k_text_part2).arrange(DOWN, buff=0.5).to_edge(UP)

        self.play(Write(k_text_part1), run_time=1.5)
        self.wait(0.5)
        self.play(Write(k_text_part2), run_time=1.5)
        self.wait(0.5)

        self.play(FadeOut(k_text_group))

        # Part 2: Show the dataset
        points_text = Text("A dataset of 10 two-dimensional points.", font_size=36).to_edge(UP)

        axes = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 6, 2],
            x_length=10,
            y_length=6,
            axis_config={"color": GRAY}
        ).add_coordinates()
        
        point_coords = [
            (2, 3), (2.5, 1), (3, 4), (4, 2), (5, 1.5),
            (5.5, 3.5), (6, 5), (7, 3), (7.5, 1), (8, 4)
        ]
        
        dots = VGroup(*[Dot(axes.c2p(x, y), color=WHITE) for x, y in point_coords])
        
        dataset_group = VGroup(axes, dots).move_to(ORIGIN)

        self.play(Write(points_text), run_time=2)
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(dot, scale=0.5) for dot in dots], lag_ratio=0.1), run_time=2)
        self.wait(0.5)

        self.play(FadeOut(points_text))

        # Part 3: Initialize centroids
        centroids_text = Text("Next, initialize the three centroids at random positions.", font_size=36).to_edge(UP)

        centroid_coords = [(3, 2.5), (5, 4.5), (7, 1.5)]
        centroid_colors = [RED, GREEN, BLUE]
        
        centroids_group = VGroup()
        animations = []

        for i, (coord, color) in enumerate(zip(centroid_coords, centroid_colors)):
            centroid_marker = Cross(scale_factor=0.3).set_color(color).set_stroke(width=8)
            centroid_marker.move_to(axes.c2p(coord[0], coord[1]))
            
            centroid_label = Text(f"C{i+1}", font_size=30, color=color)
            centroid_label.next_to(centroid_marker, UR, buff=0.1)
            
            centroid = VGroup(centroid_marker, centroid_label)
            centroids_group.add(centroid)
            animations.append(GrowFromCenter(centroid))

        self.play(Write(centroids_text), run_time=2)
        self.play(AnimationGroup(*animations, lag_ratio=0.5), run_time=1.5)
        self.wait(2)