import numpy as np
from manim import *

class Scene3(Scene):
    def construct(self):
        # CONFIG
        C_COLOR_1, C_COLOR_2, C_COLOR_3 = RED, GREEN, BLUE
        POINT_COLOR = GRAY
        SAMPLE_POINT_HIGHLIGHT_COLOR = YELLOW

        # TITLE
        title = Text("Assignment Step").to_edge(UP)

        # PLOT AREA
        plane = NumberPlane(
            x_range=(-6, 6, 2),
            y_range=(-4, 4, 2),
            x_length=7,
            y_length=6,
            background_line_style={"stroke_opacity": 0.3}
        )

        # Centroids
        c1_coord = np.array([-4, 1, 0])
        c2_coord = np.array([0, -2, 0])
        c3_coord = np.array([3, 2, 0])
        centroids_coords = [c1_coord, c2_coord, c3_coord]
        centroid_colors = [C_COLOR_1, C_COLOR_2, C_COLOR_3]

        centroids = VGroup(*[
            MathTex(r"\times", font_size=60).move_to(plane.c2p(c[0], c[1])).set_color(color)
            for c, color in zip(centroids_coords, centroid_colors)
        ])
        centroid_labels = VGroup(*[
            Text(f"C{i+1}", font_size=24).next_to(c_mob, DOWN, buff=0.2).set_color(color)
            for i, (c_mob, color) in enumerate(zip(centroids, centroid_colors))
        ])

        # Data Points
        np.random.seed(0)
        points_coords = np.random.randn(20, 2) * np.array([2.5, 1.5])
        sample_point_coord_2d = np.array([2.0, 3.0])
        points_coords = np.vstack([points_coords, sample_point_coord_2d])

        points = VGroup(*[Dot(plane.c2p(p[0], p[1]), color=POINT_COLOR, radius=0.08) for p in points_coords])
        
        plot_vgroup = VGroup(plane, centroids, centroid_labels, points)
        plot_vgroup.to_edge(LEFT)

        # --- ANIMATION ---
        self.play(Write(title), run_time=1)
        self.play(FadeIn(plot_vgroup), run_time=1.5)
        self.wait(0.5)

        # Highlight sample point
        sample_point = points[-1]
        self.play(Indicate(sample_point, color=SAMPLE_POINT_HIGHLIGHT_COLOR, scale_factor=2), run_time=1.5)
        self.play(sample_point.animate.set_color(SAMPLE_POINT_HIGHLIGHT_COLOR), run_time=0.5)
        self.wait(0.5)
        
        # Draw lines and show formula
        formula = MathTex(r"d = \sqrt{(x_p - x_c)^2 + (y_p - y_c)^2}", font_size=40).to_edge(RIGHT).shift(UP*1.5)

        lines = VGroup()
        dist_labels = VGroup()
        distances = []
        for i, (c_coord, color) in enumerate(zip(centroids_coords, centroid_colors)):
            line = DashedLine(sample_point.get_center(), plane.c2p(c_coord[0], c_coord[1]), stroke_color=color, stroke_width=3)
            dist = np.linalg.norm(sample_point_coord_2d - c_coord[:2])
            distances.append(dist)
            label = MathTex(f"d_{i+1}", font_size=30, color=color).move_to(line.get_center() + UP*0.3)
            lines.add(line)
            dist_labels.add(label)

        self.play(Write(formula), run_time=1)
        self.play(Create(lines), Write(dist_labels), run_time=1.5)
        self.wait(0.5)

        # Calculate one distance (d3 is the shortest)
        xp, yp = sample_point_coord_2d
        xc, yc = c3_coord[:2]
        
        calc_formula = MathTex(r"d_3 = \sqrt{({:.0f} - {:.0f})^2 + ({:.0f} - {:.0f})^2}".format(xp, xc, yp, yc), font_size=36, color=C_COLOR_3).next_to(formula, DOWN, buff=0.5, aligned_edge=LEFT)
        calc_step2 = MathTex(r"d_3 = \sqrt{(-1)^2 + 1^2}", font_size=36, color=C_COLOR_3).move_to(calc_formula, aligned_edge=LEFT)
        calc_step3 = MathTex(r"d_3 = \sqrt{2} \approx 1.41", font_size=36, color=C_COLOR_3).move_to(calc_step2, aligned_edge=LEFT)

        self.play(TransformMatchingTex(formula.copy(), calc_formula), run_time=1.5)
        self.wait(1)
        self.play(TransformMatchingTex(calc_formula, calc_step2), run_time=1.5)
        self.wait(1)
        self.play(TransformMatchingTex(calc_step2, calc_step3), run_time=1.5)
        self.wait(0.5)

        # Show all distances and highlight minimum
        dist_texts = VGroup(*[
            Text(f"d{i+1} \u2248 {dist:.2f}", font_size=28, color=centroid_colors[i])
            for i, dist in enumerate(distances)
        ]).arrange(DOWN, buff=0.2).next_to(calc_step3, DOWN, buff=0.5, aligned_edge=LEFT)
        
        min_dist_index = np.argmin(distances)
        min_dist_box = SurroundingRectangle(dist_texts[min_dist_index], color=YELLOW, buff=0.1)
        
        self.play(Write(dist_texts), run_time=1)
        self.play(Create(min_dist_box), run_time=1)
        self.wait(1)

        # Assign sample point to cluster
        self.play(
            FadeOut(min_dist_box, formula, calc_step3, dist_texts),
            FadeOut(lines[0], lines[1], dist_labels[0], dist_labels[1]),
            lines[min_dist_index].animate.set_stroke(width=5, opacity=1),
            sample_point.animate.set_color(centroid_colors[min_dist_index]),
            run_time=2
        )
        self.wait(0.5)
        self.play(FadeOut(lines[min_dist_index], dist_labels[min_dist_index]), run_time=1)
        self.wait(0.5)
        
        # Assign all other points
        animations = []
        for i, p_dot in enumerate(points):
            if i < len(points_coords)-1:
                p_coord = points_coords[i]
                dists = [np.linalg.norm(p_coord - c_coord[:2]) for c_coord in centroids_coords]
                closest_centroid_index = np.argmin(dists)
                target_color = centroid_colors[closest_centroid_index]
                animations.append(p_dot.animate.set_color(target_color))

        self.play(LaggedStart(*animations, lag_ratio=0.1), run_time=2.5)
        self.wait(1.5)