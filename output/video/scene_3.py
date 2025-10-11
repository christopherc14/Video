from manim import *

class Scene3(Scene):
    def construct(self):
        # Create array elements
        numbers = [2, 4, 6, 7, 8]
        
        # Create rectangles for array elements
        rectangles = []
        number_texts = []
        
        for i, num in enumerate(numbers):
            rect = Rectangle(width=1.0, height=1.0, color=WHITE, fill_opacity=0.2)
            rect.move_to(LEFT * 2 + RIGHT * i * 1.2)
            rectangles.append(rect)
            
            text = Text(str(num), font_size=24, color=WHITE)
            text.move_to(rect.get_center())
            number_texts.append(text)
        
        # Create index labels
        index_labels = []
        for i in range(5):
            label = Text(str(i), font_size=18, color=GRAY)
            label.move_to(rectangles[i].get_center() + DOWN * 0.8)
            index_labels.append(label)
        
        # Display array
        self.play(
            *[Create(rect) for rect in rectangles],
            *[Write(text) for text in number_texts],
            *[Write(label) for label in index_labels],
            run_time=2.0
        )
        
        self.wait(0.5)
        
        # Create low pointer arrow
        low_arrow = Arrow(
            start=rectangles[0].get_center() + DOWN * 1.8,
            end=rectangles[0].get_center() + DOWN * 1.2,
            color=RED,
            buff=0.1
        )
        
        low_label = Text("low=0", font_size=20, color=RED)
        low_label.move_to(rectangles[0].get_center() + DOWN * 2.2)
        
        # Create high pointer arrow
        high_arrow = Arrow(
            start=rectangles[4].get_center() + DOWN * 1.8,
            end=rectangles[4].get_center() + DOWN * 1.2,
            color=BLUE,
            buff=0.1
        )
        
        high_label = Text("high=4", font_size=20, color=BLUE)
        high_label.move_to(rectangles[4].get_center() + DOWN * 2.2)
        
        # Show low pointer first
        self.play(
            Create(low_arrow),
            Write(low_label),
            run_time=1.5
        )
        
        self.wait(0.5)
        
        # Show high pointer
        self.play(
            Create(high_arrow),
            Write(high_label),
            run_time=1.5
        )
        
        # Add title text
        title = Text("Binary Search: Initial Pointers", font_size=28, color=YELLOW)
        title.move_to(UP * 2.5)
        
        self.play(Write(title), run_time=1.0)
        
        # Highlight the search range
        range_highlight = Rectangle(
            width=5.2,
            height=1.2,
            color=GREEN,
            fill_opacity=0.1,
            stroke_width=3
        )
        range_highlight.move_to(LEFT * 0.4)
        
        self.play(Create(range_highlight), run_time=1.0)
        
        # Add range label
        range_label = Text("Current Search Range", font_size=18, color=GREEN)
        range_label.move_to(UP * 1.8)
        
        self.play(Write(range_label), run_time=1.0)
        
        self.wait(1.0)