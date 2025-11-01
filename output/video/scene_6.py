from manim import *
import numpy as np

class Scene6(Scene):
    def construct(self):
        # Set a seed for reproducibility of random data points
        np.random.seed(0)

        # Define properties for three distinct clusters
        n_points_per_cluster = 75
        cluster_definitions = [
            {"mean": [-3, 1.5, 0], "cov": [[0.6, 0.2, 0], [0.2, 0.6, 0], [0, 0, 0]], "color": BLUE},
            {"mean": [3, 2, 0], "cov": [[0.7, -0.3, 0], [-0.3, 0.7, 0], [0, 0, 0]], "color": GREEN},
            {"mean": [0, -3, 0], "cov": [[0.8, 0.1, 0], [0.1, 0.5, 0], [0, 0, 0]], "color": RED},
        ]

        # A list to hold VGroups of dots for each cluster
        cluster_dot_groups = []
        # A VGroup to hold all dots for easy manipulation and layout
        all_dots = VGroup()

        for definition in cluster_definitions:
            points = np.random.multivariate_normal(definition["mean"], definition["cov"], n_points_per_cluster)
            dots = VGroup(*[Dot(point, radius=0.06, color=definition["color"]) for point in points])
            cluster_dot_groups.append(dots)
            all_dots.add(dots)

        # Ensure the entire visualization is perfectly centered on the screen
        all_dots.center()

        # Start animation: show the final clustered data points
        self.play(FadeIn(all_dots, lag_ratio=0.05), run_time=2)
        self.wait(1)

        # --- Convergence Visuals ---
        
        # Calculate final centroids from the MObject positions and mark them with an 'X'
        centroids_data = [] # To store center coords and associated dots for later use
        centroid_markers = VGroup()
        for dot_group in cluster_dot_groups:
            center_coord = np.mean([d.get_center() for d in dot_group.submobjects], axis=0)
            centroids_data.append({"center": center_coord, "dots": dot_group})
            marker = Tex("X", color=YELLOW).scale(0.8).move_to(center_coord)
            centroid_markers.add(marker)
        
        self.play(LaggedStart(*[Write(c) for c in centroid_markers], lag_ratio=0.5), run_time=2)
        self.wait(1)

        # Draw faint dashed circles to illustrate cluster regions
        cluster_circles = VGroup()
        for data in centroids_data:
            center = data["center"]
            dot_centers = [d.get_center() for d in data["dots"].submobjects]
            
            # Calculate radius as 110% of the distance to the furthest point in the cluster
            max_dist = np.max([np.linalg.norm(p - center) for p in dot_centers])
            radius = max_dist * 1.1
            
            circle = DashedVMobject(
                Circle(radius=radius, color=GRAY).move_to(center),
                num_dashes=40,
                dashed_ratio=0.6
            )
            cluster_circles.add(circle)

        self.play(LaggedStart(*[Create(c) for c in cluster_circles], lag_ratio=0.5), run_time=3)
        self.wait(1)

        # Show zero-length arrows at centroids to imply no further movement
        zero_arrows = VGroup()
        for data in centroids_data:
            center = data["center"]
            arrow = Arrow(
                start=center,
                end=center,
                buff=0,
                stroke_width=6,
                tip_length=0.25,
                color=WHITE
            )
            zero_arrows.add(arrow)

        self.play(LaggedStart(*[GrowArrow(a) for a in zero_arrows], lag_ratio=0.5), run_time=2)
        
        # Final wait to match the total narration length
        self.wait(3.5)