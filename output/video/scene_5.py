from manim import *
import numpy as np

class Scene5(Scene):
    def construct(self):
        # Title/Label for the iteration
        iteration_text = Text("Iteration 2", font_size=36).to_corner(UL)

        # Initial data points and centroids from a hypothetical Iteration 1
        # Cluster 1 (Blue)
        points_coords_blue = [
            np.array([-4, 1.5, 0]),
            np.array([-3, 2, 0]),
            np.array([-5, 0, 0]),
            np.array([-3.5, -1, 0]),
        ]
        # Cluster 2 (Green)
        points_coords_green = [
            np.array([4, 1.5, 0]),
            np.array([3, 2, 0]),
            np.array([5, 0, 0]),
            np.array([3.5, -1, 0]),
        ]
        
        # Points that are visually ambiguous and will be reassigned for demonstration
        point_to_reassign_b_to_g_coord = np.array([-0.5, 1, 0])
        point_to_reassign_g_to_b_coord = np.array([0.5, -1.5, 0])

        initial_centroid1_coord = np.array([-3, 0.5, 0])
        initial_centroid2_coord = np.array([3, 0.5, 0])

        # Create Mobjects for points
        dots_blue = VGroup(*[Dot(p, color=BLUE) for p in points_coords_blue])
        dots_green = VGroup(*[Dot(p, color=GREEN) for p in points_coords_green])
        dot_reassign_b_to_g = Dot(point_to_reassign_b_to_g_coord, color=BLUE)
        dot_reassign_g_to_b = Dot(point_to_reassign_g_to_b_coord, color=GREEN)
        
        all_points_initial = VGroup(dots_blue, dots_green, dot_reassign_b_to_g, dot_reassign_g_to_b)

        # Create Mobjects for centroids
        centroid1 = Cross(scale_factor=0.35, stroke_width=6).move_to(initial_centroid1_coord).set_color(RED)
        centroid2 = Cross(scale_factor=0.35, stroke_width=6).move_to(initial_centroid2_coord).set_color(RED)
        c1_label = Text("C1", font_size=24, color=WHITE).next_to(centroid1, DR, buff=0.1)
        c2_label = Text("C2", font_size=24, color=WHITE).next_to(centroid2, DR, buff=0.1)
        
        centroids_group = VGroup(centroid1, centroid2, c1_label, c2_label)
        
        # Display the initial state
        self.play(Write(iteration_text))
        self.play(FadeIn(all_points_initial, scale=0.5), FadeIn(centroids_group, scale=0.5))
        self.wait(1)

        # === Step 1: Re-assign points ===
        step1_text = Text("Step 1: Re-assign points to the nearest centroid", font_size=32).to_edge(UP)
        self.play(Write(step1_text))
        
        # Highlight and animate color change for reassigned points
        self.play(
            Indicate(dot_reassign_b_to_g, color=YELLOW),
            Indicate(dot_reassign_g_to_b, color=YELLOW)
        )
        self.play(
            dot_reassign_b_to_g.animate.set_color(GREEN),
            dot_reassign_g_to_b.animate.set_color(BLUE),
            run_time=1.5
        )
        self.wait(1)
        self.play(FadeOut(step1_text))

        # === Step 2: Update centroids ===
        step2_text = Text("Step 2: Update centroids to the mean of new clusters", font_size=32).to_edge(UP)
        self.play(Write(step2_text))

        # Calculate new centroid positions based on the new assignments
        new_centroid1_coord = np.mean([p.get_center() for p in dots_blue] + [dot_reassign_g_to_b.get_center()], axis=0)
        new_centroid2_coord = np.mean([p.get_center() for p in dots_green] + [dot_reassign_b_to_g.get_center()], axis=0)

        # Create arrows to visualize the movement
        arrow1 = Arrow(centroid1.get_center(), new_centroid1_coord, buff=0.1, color=YELLOW)
        arrow2 = Arrow(centroid2.get_center(), new_centroid2_coord, buff=0.1, color=YELLOW)
        
        self.play(GrowArrow(arrow1), GrowArrow(arrow2))
        
        # Animate the centroids and their labels moving to the new positions
        self.play(
            centroid1.animate.move_to(new_centroid1_coord),
            c1_label.animate.next_to(new_centroid1_coord, DR, buff=0.1),
            centroid2.animate.move_to(new_centroid2_coord),
            c2_label.animate.next_to(new_centroid2_coord, DR, buff=0.1),
            run_time=2
        )
        self.wait(0.5)
        self.play(FadeOut(arrow1), FadeOut(arrow2), FadeOut(step2_text))
        self.wait(0.5)

        # === Optional: Display coordinate table ===
        table_data = [
            ["C1 (Old)", f"{initial_centroid1_coord[0]:.2f}", f"{initial_centroid1_coord[1]:.2f}"],
            ["C1 (New)", f"{new_centroid1_coord[0]:.2f}", f"{new_centroid1_coord[1]:.2f}"],
            ["C2 (Old)", f"{initial_centroid2_coord[0]:.2f}", f"{initial_centroid2_coord[1]:.2f}"],
            ["C2 (New)", f"{new_centroid2_coord[0]:.2f}", f"{new_centroid2_coord[1]:.2f}"],
        ]
        table = MobjectTable(
            table_data,
            col_labels=[Text("Centroid"), Text("X"), Text("Y")],
            include_outer_lines=True,
            line_config={"stroke_width": 2, "color": GRAY}
        ).scale(0.5)
        
        # Group the visual plot elements
        plot_group = VGroup(all_points_initial, centroids_group)
        
        # Arrange the plot and table side-by-side using VGroup and arrange
        main_layout = VGroup(plot_group, table).arrange(RIGHT, buff=1.0).move_to(ORIGIN)
        
        # Animate the transition to the side-by-side layout
        self.play(
            plot_group.animate.move_to(main_layout[0].get_center()),
            FadeIn(table.move_to(main_layout[1].get_center()))
        )
        self.wait(2.5)

        # === Conclusion ===
        convergence_text = Text("Repeat until convergence...", font_size=36, color=WHITE).to_edge(DOWN)
        
        # Fade out the table and move the plot back to the center
        self.play(
            FadeOut(table),
            plot_group.animate.move_to(ORIGIN)
        )
        self.play(Write(convergence_text))
        self.wait(2)