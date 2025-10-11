from manim import *

class Scene6(Scene):
    def construct(self):
        # Create array with elements
        array_elements = [2, 5, 8, 12, 16, 23, 38, 45, 67, 78]
        
        # Create rectangles for array elements
        rectangles = []
        numbers = []
        for i, num in enumerate(array_elements):
            rect = Rectangle(width=0.8, height=0.8, color=WHITE)
            rect.move_to(LEFT * 4 + RIGHT * i * 0.9)
            rectangles.append(rect)
            
            number = Text(str(num), font_size=24, color=WHITE)
            number.move_to(rect.get_center())
            numbers.append(number)
        
        # Create index labels
        index_labels = []
        for i in range(len(array_elements)):
            label = Text(str(i), font_size=18, color=GRAY)
            label.move_to(rectangles[i].get_center() + DOWN * 0.7)
            index_labels.append(label)
        
        # Create pointer labels
        low_text = Text("low", font_size=20, color=GREEN)
        high_text = Text("high", font_size=20, color=RED)
        mid_text = Text("mid", font_size=20, color=BLUE)
        
        # Position pointers initially (low=0, high=1 from previous scene)
        low_text.move_to(rectangles[0].get_center() + DOWN * 1.5)
        high_text.move_to(rectangles[1].get_center() + DOWN * 1.5)
        
        # Create calculation text
        calc_title = Text("Mid calculation:", font_size=24, color=WHITE)
        calc_title.move_to(UP * 2.5)
        
        calc_formula = Text("mid = (low + high) ÷ 2", font_size=20, color=WHITE)
        calc_formula.move_to(UP * 2)
        
        calc_substitution = Text("mid = (0 + 1) ÷ 2 = 0", font_size=20, color=YELLOW)
        calc_substitution.move_to(UP * 1.5)
        
        # Element highlight text
        element_text = Text("Element at index 0 is 2", font_size=20, color=WHITE)
        element_text.move_to(UP * 0.8)
        
        # Display initial elements
        self.play(
            *[Create(rect) for rect in rectangles],
            *[Write(num) for num in numbers],
            *[Write(label) for label in index_labels],
            run_time=1.5
        )
        
        # Show existing pointers
        self.play(
            Write(low_text),
            Write(high_text),
            run_time=1
        )
        
        # Show calculation process
        self.play(Write(calc_title), run_time=1)
        self.wait(0.5)
        
        self.play(Write(calc_formula), run_time=1)
        self.wait(0.5)
        
        self.play(Write(calc_substitution), run_time=1.5)
        self.wait(1)
        
        # Position mid pointer at index 0
        mid_text.move_to(rectangles[0].get_center() + DOWN * 2.2)
        self.play(Write(mid_text), run_time=1)
        
        # Highlight index 0 rectangle
        self.play(
            rectangles[0].animate.set_color(BLUE),
            rectangles[0].animate.set_fill(BLUE, opacity=0.3),
            run_time=1
        )
        
        # Circle the number 2
        circle_highlight = Circle(radius=0.5, color=YELLOW)
        circle_highlight.move_to(numbers[0].get_center())
        self.play(Create(circle_highlight), run_time=1)
        
        # Show element identification text
        self.play(Write(element_text), run_time=1.5)
        
        # Final pause
        self.wait(1.5)