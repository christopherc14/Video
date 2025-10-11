from manim import *

class Scene2(Scene):
    def construct(self):
        # Create title
        title = Text("Binary Search: Divide and Conquer", font_size=36, color=WHITE)
        title.to_edge(UP)
        
        # Create sorted array with numbers
        array_values = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
        array_boxes = []
        array_texts = []
        
        # Position array in center
        start_x = -4.5
        box_width = 0.9
        box_height = 0.8
        
        for i, value in enumerate(array_values):
            box = Rectangle(width=box_width, height=box_height, color=BLUE, fill_opacity=0.3)
            box.move_to([start_x + i * box_width, 0, 0])
            
            text = Text(str(value), font_size=24, color=WHITE)
            text.move_to(box.get_center())
            
            array_boxes.append(box)
            array_texts.append(text)
        
        array_group = VGroup(*array_boxes, *array_texts)
        
        # Create magnifying glass
        glass_circle = Circle(radius=0.8, color=YELLOW, stroke_width=4)
        glass_handle = Rectangle(width=0.1, height=0.6, color=YELLOW, fill_opacity=1)
        glass_handle.next_to(glass_circle, DOWN + RIGHT, buff=0)
        glass_handle.rotate(PI/4)
        
        magnifying_glass = VGroup(glass_circle, glass_handle)
        magnifying_glass.move_to([0, 2, 0])
        
        # Create division line
        division_line = Line(start=[0, -1.5, 0], end=[0, 1.5, 0], color=RED, stroke_width=4)
        
        # Create labels for halves
        left_label = Text("Left Half", font_size=20, color=GREEN)
        left_label.move_to([-2.5, -1.5, 0])
        
        right_label = Text("Right Half", font_size=20, color=GREEN)
        right_label.move_to([2.5, -1.5, 0])
        
        # Animation sequence
        self.play(Write(title), run_time=1.5)
        self.wait(0.5)
        
        # Show the sorted array
        self.play(
            *[Create(box) for box in array_boxes],
            *[Write(text) for text in array_texts],
            run_time=2
        )
        self.wait(1)
        
        # Introduce magnifying glass
        self.play(FadeIn(magnifying_glass), run_time=1)
        self.wait(0.5)
        
        # Move magnifying glass over the array
        self.play(
            magnifying_glass.animate.move_to([0, 0.5, 0]),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Show division of array
        self.play(Create(division_line), run_time=1)
        self.wait(0.5)
        
        # Highlight left and right halves
        left_boxes = array_boxes[:5]
        right_boxes = array_boxes[5:]
        
        self.play(
            *[box.animate.set_fill(GREEN, 0.5) for box in left_boxes],
            Write(left_label),
            run_time=1
        )
        self.wait(0.5)
        
        self.play(
            *[box.animate.set_fill(PURPLE, 0.5) for box in right_boxes],
            Write(right_label),
            run_time=1
        )
        self.wait(0.5)
        
        # Move magnifying glass to show the division concept
        self.play(
            magnifying_glass.animate.move_to([-2.25, 0.5, 0]),
            run_time=1
        )
        self.wait(0.3)
        
        self.play(
            magnifying_glass.animate.move_to([2.25, 0.5, 0]),
            run_time=1
        )
        self.wait(0.5)
        
        # Final highlight of the efficiency
        efficiency_text = Text("O(log n) - Much Faster!", font_size=28, color=YELLOW)
        efficiency_text.move_to([0, -2.5, 0])
        
        self.play(Write(efficiency_text), run_time=1)
        self.wait(1)