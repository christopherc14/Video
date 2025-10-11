from manim import *

class Scene7(Scene):
    def construct(self):
        # Create the array with values
        array_values = [1, 2, 4, 7, 9]
        
        # Create rectangles for array elements
        rectangles = []
        value_texts = []
        
        for i, val in enumerate(array_values):
            rect = Rectangle(width=1, height=1, color=WHITE, fill_opacity=0)
            rect.move_to(LEFT * 2 + RIGHT * i * 1.2)
            rectangles.append(rect)
            
            text = Text(str(val), font_size=24, color=WHITE)
            text.move_to(rect.get_center())
            value_texts.append(text)
        
        # Create index labels
        index_texts = []
        for i in range(len(array_values)):
            index_text = Text(str(i), font_size=20, color=GRAY)
            index_text.move_to(rectangles[i].get_center() + DOWN * 0.8)
            index_texts.append(index_text)
        
        # Create arrows for low, mid, high
        low_arrow = Arrow(start=UP * 0.8, end=UP * 0.3, color=GREEN)
        low_arrow.move_to(rectangles[0].get_center() + UP * 0.8)
        low_label = Text("low", font_size=18, color=GREEN)
        low_label.move_to(low_arrow.get_start() + UP * 0.3)
        
        mid_arrow = Arrow(start=UP * 0.8, end=UP * 0.3, color=BLUE)
        mid_arrow.move_to(rectangles[2].get_center() + UP * 0.8)
        mid_label = Text("mid", font_size=18, color=BLUE)
        mid_label.move_to(mid_arrow.get_start() + UP * 0.3)
        
        high_arrow = Arrow(start=UP * 0.8, end=UP * 0.3, color=ORANGE)
        high_arrow.move_to(rectangles[4].get_center() + UP * 0.8)
        high_label = Text("high", font_size=18, color=ORANGE)
        high_label.move_to(high_arrow.get_start() + UP * 0.3)
        
        # Target value text
        target_text = Text("Target: 4", font_size=24, color=YELLOW)
        target_text.move_to(UP * 2.5)
        
        # Display the initial setup
        self.add(*rectangles)
        self.add(*value_texts)
        self.add(*index_texts)
        self.add(low_arrow, low_label)
        self.add(mid_arrow, mid_label)
        self.add(high_arrow, high_label)
        self.add(target_text)
        
        self.wait(1)
        
        # Highlight the comparison - 2 vs 4
        comparison_text = Text("Compare: 2 vs 4", font_size=20, color=WHITE)
        comparison_text.move_to(DOWN * 2.5)
        self.play(Write(comparison_text))
        
        # Highlight the mid element (2)
        self.play(rectangles[2].animate.set_fill(BLUE, opacity=0.3))
        self.wait(1)
        
        # Show that 2 is less than 4
        less_than_text = Text("2 < 4", font_size=20, color=WHITE)
        less_than_text.move_to(DOWN * 2)
        self.play(Transform(comparison_text, less_than_text))
        self.wait(1)
        
        # Show red cross on 2
        cross_line1 = Line(
            rectangles[2].get_corner(DL) + 0.1 * (UR + DL),
            rectangles[2].get_corner(UR) + 0.1 * (DL + UR),
            color=RED,
            stroke_width=4
        )
        cross_line2 = Line(
            rectangles[2].get_corner(UL) + 0.1 * (DR + UL),
            rectangles[2].get_corner(DR) + 0.1 * (UL + DR),
            color=RED,
            stroke_width=4
        )
        
        self.play(Create(cross_line1), Create(cross_line2))
        self.wait(1)
        
        # Show that 4 must be in right half
        right_half_text = Text("4 must be in right half", font_size=18, color=YELLOW)
        right_half_text.move_to(DOWN * 1.5)
        self.play(Write(right_half_text))
        self.wait(1)
        
        # Show the formula: low = mid + 1
        formula_text = Text("low = mid + 1 = 2 + 1 = 3", font_size=18, color=GREEN)
        formula_text.move_to(DOWN * 1)
        self.play(Write(formula_text))
        self.wait(1.5)
        
        # But since we're using index 1 (not value 3), correct it
        correction_text = Text("low moves to index 1", font_size=18, color=GREEN)
        correction_text.move_to(DOWN * 1)
        self.play(Transform(formula_text, correction_text))
        self.wait(1)
        
        # Animate low arrow moving from index 0 to index 1
        new_low_arrow = Arrow(start=UP * 0.8, end=UP * 0.3, color=GREEN)
        new_low_arrow.move_to(rectangles[1].get_center() + UP * 0.8)
        new_low_label = Text("low", font_size=18, color=GREEN)
        new_low_label.move_to(new_low_arrow.get_start() + UP * 0.3)
        
        self.play(
            Transform(low_arrow, new_low_arrow),
            Transform(low_label, new_low_label),
            run_time=2
        )
        
        # Reset the mid element color
        self.play(rectangles[2].animate.set_fill(WHITE, opacity=0))
        
        self.wait(2)