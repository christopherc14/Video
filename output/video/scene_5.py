from manim import *

class Scene5(Scene):
    def construct(self):
        # Create array elements
        array_elements = [Rectangle(width=1, height=1, color=WHITE) for _ in range(5)]
        array_values = [Text("2", color=WHITE, font_size=36), 
                       Text("3", color=WHITE, font_size=36),
                       Text("4", color=WHITE, font_size=36), 
                       Text("5", color=WHITE, font_size=36),
                       Text("7", color=WHITE, font_size=36)]
        
        # Position array elements
        for i, (rect, value) in enumerate(zip(array_elements, array_values)):
            rect.move_to(LEFT * 2 + RIGHT * i * 1.2)
            value.move_to(rect.get_center())
        
        # Create array group
        array_group = VGroup(*array_elements, *array_values)
        
        # Create index labels
        index_labels = []
        for i in range(5):
            label = Text(str(i), color=GRAY, font_size=24)
            label.move_to(array_elements[i].get_center() + DOWN * 0.8)
            index_labels.append(label)
        
        # Create arrows
        low_arrow = Arrow(start=UP*0.5, end=DOWN*0.5, color=GREEN, stroke_width=4)
        low_arrow.next_to(array_elements[0], UP, buff=0.3)
        low_text = Text("low", color=GREEN, font_size=20)
        low_text.next_to(low_arrow, UP, buff=0.1)
        
        high_arrow = Arrow(start=UP*0.5, end=DOWN*0.5, color=RED, stroke_width=4)
        high_arrow.next_to(array_elements[4], UP, buff=0.3)
        high_text = Text("high", color=RED, font_size=20)
        high_text.next_to(high_arrow, UP, buff=0.1)
        
        mid_arrow = Arrow(start=UP*0.5, end=DOWN*0.5, color=BLUE, stroke_width=4)
        mid_arrow.next_to(array_elements[2], UP, buff=0.8)
        mid_text = Text("mid", color=BLUE, font_size=20)
        mid_text.next_to(mid_arrow, UP, buff=0.1)
        
        # Create target display
        target_text = Text("Target: 4", color=YELLOW, font_size=32)
        target_text.move_to(UP * 2.5)
        
        # Create comparison text
        comparison_text = Text("Compare: 5 > 4", color=WHITE, font_size=28)
        comparison_text.move_to(DOWN * 2)
        
        # Add all initial elements
        self.add(array_group, *index_labels, low_arrow, low_text, 
                high_arrow, high_text, mid_arrow, mid_text, target_text)
        
        self.wait(1)
        
        # Highlight the mid element (5) and show comparison
        self.play(
            array_elements[2].animate.set_color(BLUE),
            array_values[2].animate.set_color(BLUE),
            Write(comparison_text)
        )
        self.wait(2)
        
        # Show 5 with red cross
        cross_line1 = Line(start=LEFT*0.3+UP*0.3, end=RIGHT*0.3+DOWN*0.3, color=RED, stroke_width=6)
        cross_line2 = Line(start=LEFT*0.3+DOWN*0.3, end=RIGHT*0.3+UP*0.3, color=RED, stroke_width=6)
        cross_line1.move_to(array_elements[2].get_center())
        cross_line2.move_to(array_elements[2].get_center())
        
        self.play(
            Create(cross_line1),
            Create(cross_line2)
        )
        self.wait(2)
        
        # Show decision text
        decision_text = Text("5 > 4, so search left half", color=ORANGE, font_size=24)
        decision_text.move_to(DOWN * 2.8)
        
        self.play(Write(decision_text))
        self.wait(2)
        
        # Calculate new high position (mid - 1 = 2 - 1 = 1)
        new_high_arrow = Arrow(start=UP*0.5, end=DOWN*0.5, color=RED, stroke_width=4)
        new_high_arrow.next_to(array_elements[1], UP, buff=0.3)
        new_high_text = Text("high", color=RED, font_size=20)
        new_high_text.next_to(new_high_arrow, UP, buff=0.1)
        
        # Show the movement: high = mid - 1
        movement_text = Text("high = mid - 1 = 1", color=RED, font_size=24)
        movement_text.move_to(DOWN * 3.5)
        
        self.play(Write(movement_text))
        self.wait(1.5)
        
        # Animate high arrow moving from index 4 to index 1
        self.play(
            Transform(high_arrow, new_high_arrow),
            Transform(high_text, new_high_text),
            run_time=2
        )
        
        # Highlight the new search space (indices 0 and 1)
        self.play(
            array_elements[0].animate.set_color(GREEN),
            array_elements[1].animate.set_color(GREEN),
            array_values[0].animate.set_color(GREEN),
            array_values[1].animate.set_color(GREEN),
            array_elements[3].animate.set_color(GRAY),
            array_elements[4].animate.set_color(GRAY),
            array_values[3].animate.set_color(GRAY),
            array_values[4].animate.set_color(GRAY)
        )
        
        self.wait(2)
        
        # Final summary
        summary_text = Text("New search range: [0, 1]", color=GREEN, font_size=28)
        summary_text.move_to(UP * 3)
        
        self.play(Write(summary_text))
        self.wait(2)