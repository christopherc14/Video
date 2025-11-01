from manim import *
import numpy as np

class Scene1(Scene):
    def construct(self):
        # Set a seed for reproducibility
        np.random.seed(0)

        # Define and arrange the text definitions
        clustering_text = Text("Clustering: grouping similar points", font_size=36)
        centroid_text = Text("Centroid: mean of cluster points", font_size=36)

        definitions = VGroup(clustering_text, centroid_text).arrange(DOWN, buff=0.5)
        definitions.to_edge(UP, buff=0.75)

        # Generate coordinates for three distinct clusters
        cluster1_coords = np.random.randn(40, 2) * 0.8 + np.array([-3, 1])
        cluster2_coords = np.random.randn(40, 2) * 0.8 + np.array([3, 2])
        cluster3_coords = np.random.randn(40, 2) * 0.8 + np.array([0, -2])
        all_coords = np.vstack([cluster1_coords, cluster2_coords, cluster3_coords])

        # Create a VGroup of Dot mobjects from the coordinates
        dots = VGroup(*[Dot(point=[c[0], c[1], 0], color=GRAY) for c in all_coords])
        dots.scale(0.7) # Scale the entire group of dots for a better fit
        dots.next_to(definitions, DOWN, buff=0.8)

        # Animation sequence
        # Narration Part 1: Introduce Clustering and show unlabeled data
        self.play(
            Write(clustering_text, run_time=2.5),
            FadeIn(dots, run_time=2.5)
        )
        self.wait(3.5) # Corresponds to "...based on their features."

        # Narration Part 2 & 3: Define Centroids
        self.play(Write(centroid_text, run_time=3))
        # Hold the final scene for the remainder of the narration
        self.wait(13.5) # 22.5s total = 2.5s + 3.5s + 3s + 13.5s