from manim import *

class Scene8(Scene):
    def construct(self):
        # Create the array with values
        array_values = [1, 4, 7, 9, 12]
        array_boxes = VGroup()
        array_texts = VGroup()
        
        # Create array visualization
        for i, value in enumerate(array_values):
            box = Rectangle(width=1, height=1, color=WHITE, fill_opacity=0.1)
            box.move_to(LEFT * 2 + RIGHT * i * 1.2)
            text = Text(str(value), font_size=24, color=WHITE)
            text.move_to(box.get_center())
            array_boxes.add(box)
            array_texts.add(text)
        
        # Create index labels
        index_labels = VGroup()
        for i in range(len(array_values)):
            label = Text(str(i), font_size=20, color=GRAY)
            label.move_to(array_boxes[i].get_center() + DOWN * 0.8)
            index_labels.add(label)
        
        # Create pointer labels
        low_label = Text("low", font_size=20, color=BLUE)
        high_label = Text("high", font_size=20, color=RED)
        mid_label = Text("mid", font_size=20, color=YELLOW)
        
        # Position pointers at index 1
        low_label.move_to(array_boxes[1].get_center() + UP * 1.2 + LEFT * 0.3)
        high_label.move_to(array_boxes[1].get_center() + UP * 1.2 + RIGHT * 0.3)
        mid_label.move_to(array_boxes[1].get_center() + UP * 0.8)
        
        # Create arrows pointing to index 1
        low_arrow = Arrow(low_label.get_bottom(), array_boxes[1].get_top(), color=BLUE, buff=0.1)
        high_arrow = Arrow(high_label.get_bottom(), array_boxes[1].get_top(), color=RED, buff=0.1)
        mid_arrow = Arrow(mid_label.get_bottom(), array_boxes[1].get_top(), color=YELLOW, buff=0.1)
        
        # Create target display
        target_text = Text("Target: 4", font_size=24, color=WHITE)
        target_text.move_to(UP * 2.5)
        
        # Create calculation display
        calc_text = Text("Mid = (1 + 1) ÷ 2 = 1", font_size=20, color=YELLOW)
        calc_text.move_to(DOWN * 2)
        
        # Create found message
        found_text = Text("Found at index 1", font_size=24, color=GREEN)
        found_text.move_to(DOWN * 3)
        
        # Create checkmark
        checkmark = Text("✓", font_size=36, color=GREEN)
        checkmark.move_to(found_text.get_right() + RIGHT * 0.5)
        
        # Show initial setup
        self.play(
            Create(array_boxes),
            Write(array_texts),
            Write(index_labels),
            Write(target_text),
            run_time=2
        )
        
        self.wait(1)
        
        # Show both pointers pointing to index 1
        self.play(
            Write(low_label),
            Write(high_label),
            Create(low_arrow),
            Create(high_arrow),
            run_time=2
        )
        
        self.wait(1)
        
        # Show mid calculation
        self.play(
            Write(calc_text),
            run_time=2
        )
        
        self.wait(1)
        
        # Show mid pointer
        self.play(
            Write(mid_label),
            Create(mid_arrow),
            run_time=1.5
        )
        
        self.wait(1)
        
        # Highlight index 1 and circle the value 4
        highlight_box = Rectangle(width=1.2, height=1.2, color=GREEN, stroke_width=4)
        highlight_box.move_to(array_boxes[1].get_center())
        
        value_circle = Circle(radius=0.4, color=GREEN, stroke_width=4)
        value_circle.move_to(array_texts[1].get_center())
        
        self.play(
            Create(highlight_box),
            Create(value_circle),
            array_texts[1].animate.set_color(GREEN),
            run_time=2
        )
        
        self.wait(1)
        
        # Show found message with checkmark
        self.play(
            Write(found_text),
            Write(checkmark),
            run_time=2
        )
        
        self.wait(2)