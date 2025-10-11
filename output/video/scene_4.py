from manim import *

class Scene4(Scene):
    def construct(self):
        # Array elements and indices
        array_elements = [1, 3, 5, 7, 9]
        
        # Create array visualization
        rectangles = []
        numbers = []
        indices = []
        
        for i in range(5):
            # Create rectangle for each element
            rect = Rectangle(width=1.2, height=0.8, color=WHITE, fill_opacity=0.1)
            rect.move_to(LEFT * 2.4 + RIGHT * i * 1.4)
            rectangles.append(rect)
            
            # Create number inside rectangle
            num = Text(str(array_elements[i]), font_size=32, color=WHITE)
            num.move_to(rect.get_center())
            numbers.append(num)
            
            # Create index below rectangle
            idx = Text(str(i), font_size=24, color=GRAY)
            idx.move_to(rect.get_center() + DOWN * 0.8)
            indices.append(idx)
        
        # Create array group
        array_group = VGroup(*rectangles, *numbers, *indices)
        array_group.move_to(UP * 1.5)
        
        # Display array
        self.play(Create(array_group))
        self.wait(1.0)
        
        # Show low and high pointers
        low_arrow = Arrow(start=UP*0.3, end=DOWN*0.3, color=GREEN)
        low_arrow.move_to(rectangles[0].get_center() + DOWN * 1.5)
        low_label = Text("low = 0", font_size=20, color=GREEN)
        low_label.next_to(low_arrow, DOWN, buff=0.1)
        
        high_arrow = Arrow(start=UP*0.3, end=DOWN*0.3, color=RED)
        high_arrow.move_to(rectangles[4].get_center() + DOWN * 1.5)
        high_label = Text("high = 4", font_size=20, color=RED)
        high_label.next_to(high_arrow, DOWN, buff=0.1)
        
        self.play(
            Create(low_arrow),
            Write(low_label),
            Create(high_arrow),
            Write(high_label)
        )
        self.wait(1.5)
        
        # Show calculation text
        calc_text = Text("Calculate middle index:", font_size=28, color=YELLOW)
        calc_text.move_to(DOWN * 0.5)
        
        formula = Text("middle = (low + high) ÷ 2", font_size=24, color=WHITE)
        formula.next_to(calc_text, DOWN, buff=0.3)
        
        self.play(Write(calc_text))
        self.wait(0.5)
        self.play(Write(formula))
        self.wait(1.0)
        
        # Show substitution
        substitution = Text("middle = (0 + 4) ÷ 2", font_size=24, color=WHITE)
        substitution.move_to(formula.get_center() + DOWN * 0.6)
        
        self.play(Write(substitution))
        self.wait(1.0)
        
        # Show result
        result = Text("middle = 2", font_size=24, color=YELLOW)
        result.move_to(substitution.get_center() + DOWN * 0.6)
        
        self.play(Write(result))
        self.wait(1.0)
        
        # Highlight middle index
        rectangles[2].set_stroke(YELLOW, width=4)
        self.play(rectangles[2].animate.set_fill(YELLOW, opacity=0.3))
        self.wait(0.5)
        
        # Create middle arrow pointing to index 2
        middle_arrow = Arrow(start=UP*0.3, end=DOWN*0.3, color=YELLOW)
        middle_arrow.move_to(rectangles[2].get_center() + DOWN * 1.5)
        middle_label = Text("middle = 2", font_size=20, color=YELLOW)
        middle_label.next_to(middle_arrow, DOWN, buff=0.1)
        
        self.play(
            Create(middle_arrow),
            Write(middle_label)
        )
        self.wait(1.0)
        
        # Circle the middle element (value 5)
        circle = Circle(radius=0.5, color=BLUE, stroke_width=3)
        circle.move_to(rectangles[2].get_center())
        
        element_text = Text("Middle element is 5", font_size=24, color=BLUE)
        element_text.move_to(DOWN * 3.5)
        
        self.play(Create(circle))
        self.play(Write(element_text))
        self.wait(2.0)