from manim import *

class Scene1(Scene):
    def construct(self):
        # Create title
        title = Text("Binary Search", font_size=48, color=BLUE)
        title.to_edge(UP, buff=1)
        
        # Create array elements
        array_values = [2, 4, 5, 6, 8]
        array_boxes = []
        array_texts = []
        
        # Position array in center
        array_group = VGroup()
        box_width = 1.2
        box_height = 0.8
        
        for i, value in enumerate(array_values):
            # Create rectangle for each array element
            box = Rectangle(width=box_width, height=box_height, color=WHITE, fill_opacity=0.1)
            box.move_to(RIGHT * (i - 2) * 1.5)  # Center the array
            
            # Create text for each value
            text = Text(str(value), font_size=36, color=WHITE)
            text.move_to(box.get_center())
            
            array_boxes.append(box)
            array_texts.append(text)
            array_group.add(box, text)
        
        # Create target text
        target_text = Text("Target: 4", font_size=32, color=YELLOW)
        target_text.next_to(array_group, DOWN, buff=1.5)
        
        # Create index labels
        index_labels = []
        for i in range(len(array_values)):
            index_label = Text(str(i), font_size=24, color=GRAY)
            index_label.next_to(array_boxes[i], DOWN, buff=0.3)
            index_labels.append(index_label)
        
        # Animation sequence
        # Show title first
        self.play(Write(title), run_time=1.5)
        self.wait(0.5)
        
        # Show array elements one by one
        for i in range(len(array_values)):
            self.play(
                Create(array_boxes[i]),
                Write(array_texts[i]),
                run_time=0.4
            )
        
        # Show index labels
        self.play(*[Write(label) for label in index_labels], run_time=1)
        self.wait(0.5)
        
        # Show target
        self.play(Write(target_text), run_time=1)
        self.wait(0.5)
        
        # Highlight the target element (index 1, value 4)
        target_highlight = Rectangle(
            width=box_width + 0.2, 
            height=box_height + 0.2, 
            color=GREEN, 
            stroke_width=4
        )
        target_highlight.move_to(array_boxes[1].get_center())
        
        # Change the target element's color
        self.play(
            Create(target_highlight),
            array_texts[1].animate.set_color(GREEN),
            run_time=1
        )
        
        self.wait(1.5)