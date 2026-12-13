from math import *
from tkinter import *
from sys import platform
from time import sleep, time
from datetime import datetime
import turtle
import sympy

class RoadNetworkBuilder():
    def __init__(self):
        self.font_bold = ("Courier", 24, "bold")
        self.font_italic = ("Courier", 24, "italic")
        self.font_small_italic = ("Courier", 14, "italic")

        self.command1 = "setblock ~{} ~1 ~{} minecraft:red_wool\n"
        self.command2 = "setblock ~{} ~1 ~{} minecraft:blue_wool\n"

        world_name = "Kaupunki"
        image_name = "2026-03-15_10.27.14.png"

        if platform == "linux" or platform == "linux2":
            self.file_path = r"/home/user/.minecraft/forge 1.12.2/saves/{}/data/functions/digi/funktio1.mcfunction".format(world_name)
            self.map_file = r"/home/user/.minecraft/forge 1.12.2/screenshots/{}".format(image_name)
        elif platform == "win32":
            self.file_path = r"C:\Users\User\AppData\Roaming\.minecraft\fabric 26.1.2\saves\3D-testi\datapacks\datapakki\data\funktiot\function\funktio.mcfunction"
            #self.file_path = r"C:\Users\User\AppData\Roaming\.minecraft\fabric 26.1.2\saves\{}\datapacks\datapakki\data\funktiot\function\funktio1.mcfunction".format(world_name)
            self.map_file = r"C:\Users\User\Pictures\Screenshots\{}".format(image_name)

        if platform == "linux" or platform == "linux2":
            self.backup = r"/home/user/Työpöytä/Nykyinen projekti"
        elif platform == "win32":
            self.backup = r"C:\Users\User\PycharmProjects\pythonProject\Minecraft-ohjelmat\Nykyinen projekti"

        self.scale = 3.4

        self.first_run = True
        self.was_clicked = False
        self.drawers = []
        self.turtles = []
        self.turtles5 = []
        self.last_x_list5 = []
        self.arc_point_list = []
        self.click_number = 0

        if platform == "linux" or platform == "linux2": # for self.interpolation
            width_value = 27
        elif platform == "win32":
            width_value = 27

        self.window = Tk()
        if platform == "linux" or platform == "linux2":
            self.window.geometry('1658x850')
        elif platform == "win32":
            self.window.geometry("1654x909")
        self.window.configure(bg="#B7AAA7")
        self.window.title("Automatic Road Network Builder (ATR)")

        self.frame1 = Frame(self.window, bg="#B7AAA7", borderwidth=10)
        self.frame2 = Frame(self.window, bg="#B7AAA7", borderwidth=10)
        self.frame3 = Frame(self.window, bg="#B7AAA7", borderwidth=10)

        self.intro_message = Label(text="Input format:                "
                                        "\n +curve -curve +inverse -inverse"
                                        "\nx-min x-max y-min y-max thickness ", master=self.window, font=("Courier", 14, "bold"), bg="#B7AAA7")

        self.x_axis = Entry()
        self.y_axis = Entry()
        self.scaling = Entry()

        self.line = Button(text="Line", master=self.frame1, command=self.Line, font=self.font_bold, width=10, borderwidth=3, bg="gray")
        self.arc = Button(text="Arc", master=self.frame1, command=self.Arc, font=self.font_bold, width=10, borderwidth=3, bg="gray")
        self.run = Button(text="Run", master=self.frame1, command=self.CollectData, font=self.font_bold, width=10, borderwidth=3, foreground="lightgreen", bg="gray")
        self.map_button = Button(text="Map", master=self.frame1, command=self.Map, font=self.font_bold, width=10, borderwidth=3, foreground="blue", bg="gray")
        self.settings = Button(text="Settings", master=self.frame1, command=self.OpenSettings, font=self.font_bold, width=10, borderwidth=3, bg="gray")
        self.interpolation_button = Button(text="Interpolation polynomial", master=self.frame3, command=self.InterpolationPolynomial, font=self.font_bold, width=width_value, borderwidth=3, bg="gray")
        self.refresh_map_button = Button(text="Refresh map", master=self.frame3, command=self.RefreshMap, font=self.font_bold, width=15, borderwidth=3, foreground="orange", bg="gray")

        self.text_area = Text(self.frame2, font=self.font_small_italic, wrap="none", width=148, height=33, borderwidth=3) #86

        self.text_area_scrollbar = Scrollbar(self.frame2, orient="horizontal")

        self.text_area.config(xscrollcommand=self.text_area_scrollbar.set)
        self.text_area_scrollbar.config(command=self.text_area.xview)

        self.Initialize()

    def Initialize(self):
        self.intro_message.grid(row=0, column=0, padx=5, pady=5, sticky="NW")
        self.frame1.grid(row=0, column=1, sticky="NE")
        self.settings.grid(row=0, column=1, sticky="E")
        self.line.grid(row=0, column=2, padx=10, sticky="E")
        self.arc.grid(row=0, column=3, sticky="E")
        self.map_button.grid(row=0, column=4, padx=10, sticky="E")
        self.run.grid(row=0, column=5, sticky="E")

        self.frame2.grid(row=1, column=0, columnspan=2, sticky="NE")

        self.text_area.pack(side="top", fill="both", expand=True)
        self.text_area_scrollbar.pack(side="bottom", fill="x")

        self.frame3.grid(row=3, column=0, columnspan=2, sticky="NE")
        self.interpolation_button.grid(row=0, column=1, sticky="E")
        self.refresh_map_button.grid(row=0, column=0, padx=10, sticky="E")

        self.window.mainloop()

    def OpenSettings(self):
        self.window4 = Tk()
        self.window4.configure(bg="#B7AAA7")
        self.window4.title("Settings")
        self.window4.resizable(False, False)

        #print(self.window.winfo_width(), self.window.winfo_height())

        self.instructions1 = Label(text="Curve reflection", master=self.window4, font=self.font_bold, bg="#B7AAA7")
        self.x_axis_label = Label(text="x-axis (→)", master=self.window4, font=self.font_bold, bg="#B7AAA7")
        self.y_axis_label = Label(text="y-axis (↑)", master=self.window4, font=self.font_bold, bg="#B7AAA7")
        self.instructions2 = Label(text="Map scaling", master=self.window4, font=self.font_bold, bg="#B7AAA7")

        self.x_axis = Entry(self.window4, font=self.font_italic, width=10, borderwidth=3)
        self.y_axis = Entry(self.window4, font=self.font_italic, width=10, borderwidth=3)
        self.scaling = Entry(self.window4, font=self.font_italic, width=10, borderwidth=3)

        self.instructions1.grid(row=0, column=0, columnspan=2, padx=5, pady=5)
        self.x_axis_label.grid(row=1, column=0, padx=5, sticky="E")
        self.x_axis.grid(row=1, column=1, padx=5, sticky="W")
        self.y_axis_label.grid(row=2, pady=5, padx=5, column=0, sticky="E")
        self.y_axis.grid(row=2, column=1, padx=5, sticky="W")
        self.instructions2.grid(row=3, column=0, columnspan=2, padx=5)
        self.scaling.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

    def CollectData(self):
        with open(self.file_path,"w") as f:
            f.write(r'tellraw @a ["",{"text":"' + f"{datetime.now()}"[:-7] + r'","color":"dark_red"}]'+'\n')
            f.write(r'tellraw @a ["",{"text":"Command executed successfully with the following settings:","color":"gold"}]'+'\n')
        data = self.text_area.get("1.0", "end-1c").split("\n")

        content = []
        self.output_content = ""

        list2 = self.command2.split()
        check_command = list2[0] + " {} " + list2[4]

        for curve in data:

            if curve == "":
                continue

            self.library_positive = {}
            self.library_negative = {}

            self.thickness_positive_x = []
            self.thickness_positive_y = []
            self.thickness_negative_x = []
            self.thickness_negative_y = []

            components = curve.split()

            self.curve_positive = components[0]
            self.curve_negative = components[1]
            self.inverse_positive = components[2]
            self.inverse_negative = components[3]
            self.x_lower_bound = components[4]
            self.x_upper_bound = components[5]
            self.y_lower_bound = components[6]
            self.y_upper_bound = components[7]
            self.thickness = int(components[8])
            #self.up_from_base_height = int(components[9])
            #self.down_from_base_height = int(components[10])

            if self.curve_positive != "-":
                self.GeneratePointList(self.curve_positive, 1, 1)
            elif self.curve_negative != "-":
                self.GeneratePointList(self.curve_negative, -1, 1)
            elif self.inverse_positive != "-":
                self.GeneratePointList(self.inverse_positive, 1, -1)
            #if self.inverse_negative != "-":
            else:
                self.GeneratePointList(self.inverse_negative, -1, -1)

            self.x_reflection = self.x_axis.get()
            self.y_reflection = self.y_axis.get()

            def WriteToFile():
                list1 = self.command_text.split()
                coordinate_section = list1[1] + " " + list1[2] + " " + list1[3]

                if check_command.format(coordinate_section) in content:
                    pass
                elif self.command_text in content:
                    pass
                else:
                    self.output_content += self.command_text
                    content.append(self.command_text)

            for index in range(len(self.thickness_positive_x)):
                self.BuildCommand(self.thickness_positive_x[index], self.thickness_positive_y[index], self.command1)

                WriteToFile()

            for index in range(len(self.thickness_negative_x)):
                self.BuildCommand(self.thickness_negative_x[index], self.thickness_negative_y[index], self.command1)

                WriteToFile()

            for x in self.library_positive:
                self.BuildCommand(x, self.library_positive[x], self.command2)

                WriteToFile()

            for x in self.library_negative:
                self.BuildCommand(x, self.library_negative[x], self.command2)

                WriteToFile()

            #f.write(r'tellraw @a {"text":"'+curve+r'","italic":true,"color":"dark_green"}'+'\n')
            self.output_content += r'tellraw @a {"text":"'+curve+r'","italic":true,"color":"dark_green"}' + '\n'

        with open(self.file_path, "a") as f:
            f.write(self.output_content)

    def BuildCommand(self, x_index_list, y_index_list, command_template):
        if (self.x_reflection == "" and self.y_reflection == "") or (self.x_reflection == "x" and self.y_reflection == "z"):
            first = x_index_list
            second = y_index_list
        elif self.x_reflection == "x" and self.y_reflection == "-z":
            first = x_index_list
            second = -y_index_list
        elif self.x_reflection == "-x" and self.y_reflection == "z":
            first = -x_index_list
            second = y_index_list
        elif self.x_reflection == "-x" and self.y_reflection == "-z":
            first = -x_index_list
            second = -y_index_list
        elif self.x_reflection == "z" and self.y_reflection == "x":
            first = y_index_list
            second = x_index_list
        elif self.x_reflection == "z" and self.y_reflection == "-x":
            first = y_index_list
            second = -x_index_list
        elif self.x_reflection == "-z" and self.y_reflection == "x":
            first = -y_index_list
            second = x_index_list
        #if self.x_reflection == "-z" and self.y_reflection == "-x":
        else:
            first = -y_index_list
            second = -x_index_list

        x = int(first)
        y = int(second)

        self.command_text = command_template.format(x, y)

    def GeneratePointList(self, solution, library, state): # Builds the final point list for command generation
        if state == 1: # x --> y(x), "normal" function
            m_lower_bound = self.x_lower_bound
            m_upper_bound = self.x_upper_bound

            a_lower_bound = self.y_lower_bound
            a_upper_bound = self.y_upper_bound

            solution = solution.replace("x", "M")
        else: # y --> x(y), inverse function
            m_lower_bound = self.y_lower_bound
            m_upper_bound = self.y_upper_bound

            a_lower_bound = self.x_lower_bound
            a_upper_bound = self.x_upper_bound

            solution = solution.replace("y", "M")

        for M in range(int(m_lower_bound), int(m_upper_bound) + 1, 1):
            try:
                A = eval(solution)
            except:
                continue

            radius = round(self.thickness / 2, 4)

            if a_upper_bound != "-" and a_lower_bound != "-":
                if A > int(a_upper_bound) or A < int(a_lower_bound):
                    continue

            if state == 1:
                self.UpdateLibrary(M, A, library)
                self.GenerateThickness(M, A, radius)
            else:
                self.UpdateLibrary(A, M, library)
                self.GenerateThickness(A, M, radius)

    def GenerateThickness(self, x, y, radius): # (x, y) center point

        def Iteration(M, A, state):
            for _M in range(int(M-radius)-1, int(M+radius)+2, 1):
                try:
                    _A1 = A + sqrt(radius ** 2 - (_M - M) ** 2)
                    _A2 = A - sqrt(radius ** 2 - (_M - M) ** 2)
                    if state == 1: # M = x
                        self.UpdateLibrary(_M, _A1, 2)
                        self.UpdateLibrary(_M, _A2, -2)
                    else: # M = y
                        self.UpdateLibrary(_A1, _M, 2)
                        self.UpdateLibrary(_A2, _M, -2)
                except:
                    None

        Iteration(x, y, 1)

        Iteration(y, x, -1)

    def UpdateLibrary(self, x, y, library): # Or update the list
        if library == 1:
            self.library_positive.update({x : y})
        if library == -1:
            self.library_negative.update({x : y})
        if library == 2:
            self.thickness_positive_x.append(x)
            self.thickness_positive_y.append(y)
        if library == -2:
            self.thickness_negative_x.append(x)
            self.thickness_negative_y.append(y)

    def Line(self):
        self.window3 = Tk()
        #self.window3.geometry('479x562')
        self.window3.resizable(False, False)
        self.window3.title("Line")
        self.window3.configure(bg="#B7AAA7")

        self.frame2 = Frame(self.window3, bg="#BC9186", width=24, borderwidth=10)

        self.click_points3 = Button(self.window3, text="Add points", command=lambda: self.LineStep(1), font=self.font_bold, width=24, borderwidth=3, bg="gray")
        self.finished_clicks3 = Button(self.window3, text="Finish adding", command=lambda: self.LineStep(2), font=self.font_bold, width=24, borderwidth=3, bg="gray")
        self.finish_line = Button(self.window3, text="Done", command=lambda: self.LineStep(3), font=self.font_bold, width=24, borderwidth=3, bg="gray", foreground="blue")
        self.delete_line = Button(self.window3, text="Delete", command=lambda: self.LineStep(4), font=self.font_bold, width=24, borderwidth=3, bg="gray", foreground="red")

        self.text_point1 = Label(self.window3, text="Point 1 (x y)", font=self.font_bold, width=13, borderwidth=3, bg="#B7AAA7")
        self.text_point2 = Label(self.window3, text="Point 2 (x y)", font=self.font_bold, width=13, borderwidth=3, bg="#B7AAA7")
        self.text_thickness = Label(self.window3, text="   Thickness r", font=self.font_bold, width=15, borderwidth=3, bg="#B7AAA7")
        self.text_parallel = Label(self.frame2, text="Parallel", font=self.font_bold, width=22, borderwidth=3, bg="#BC9186")
        self.text_parallel_distance = Label(self.frame2, text="Distance and +/-", font=self.font_bold, width=22, borderwidth=3, bg="#BC9186")
        self.text_perpendicular = Label(self.frame2, text="Perpendicular", font=self.font_bold, width=22, borderwidth=3, bg="#BC9186")

        self.point1 = Entry(self.window3, font=self.font_italic, width=10, borderwidth=3)
        self.point2 = Entry(self.window3, font=self.font_italic, width=10, borderwidth=3)
        self.line_thickness = Entry(self.window3, font=self.font_italic, width=10, borderwidth=3)
        self.parallel = Entry(self.frame2, font=self.font_italic, width=22, borderwidth=3)
        self.parallel_distance = Entry(self.frame2, font=self.font_italic, width=22, borderwidth=3)
        self.perpendicular = Entry(self.frame2, font=self.font_italic, width=22, borderwidth=3)

        self.finish_line.grid(row=0, column=0, columnspan=2, pady=5, padx=5, sticky="N")
        self.click_points3.grid(row=1, column=0, columnspan=2, padx=5, sticky="N")
        self.delete_line.grid(row=2, column=0, columnspan=2, pady=5, padx=5, sticky="N")
        self.text_point1.grid(row=3, column=0, sticky="N")
        self.point1.grid(row=3, column=1, sticky="N")
        self.text_point2.grid(row=4, column=0, sticky="N")
        self.point2.grid(row=4, column=1, sticky="N")
        self.text_thickness.grid(row=5, column=0, sticky="N")
        self.line_thickness.grid(row=5, column=1, sticky="N")

        self.frame2.grid(row=6, column=0, columnspan=2, padx=5, pady=5, sticky="NWE")
        self.text_parallel.grid(row=0, column=0, padx=5, sticky="N")
        self.parallel.grid(row=1, column=0, padx=5, pady=5, sticky="N")
        self.text_parallel_distance.grid(row=2, column=0, padx=5, sticky="N")
        self.parallel_distance.grid(row=3, column=0, padx=5, pady=5, sticky="N")
        self.text_perpendicular.grid(row=4, column=0, padx=5, sticky="N")
        self.perpendicular.grid(row=5, column=0, padx=5, sticky="N")

    def LineStep(self, state):
        if state == 1: # add points
            try:
                self.click_points3.grid_forget()
                self.finished_clicks3.grid(row=1, column=0, columnspan=2, padx=5, sticky="N")
            except:
                None

            self.turtle_item1 = turtle.Turtle()
            self.turtle_item2 = turtle.Turtle()

            self.turtle_item1.hideturtle()
            self.turtle_item2.hideturtle()

            self.turtles.append(self.turtle_item1)
            self.turtles.append(self.turtle_item2)

            def click1(x, y):
                self.turtle_item1.showturtle()
                self.turtle_item1.penup()
                self.turtle_item1.goto(x , y)
                self.turtle_item1.shape("triangle")
                self.turtle_item1.color("lightgreen")
                self.turtle_item1.pendown()
                self.point1_value = f"{int(round(int(x)/self.scale, 0))} {int(round(int(y)/self.scale, 0))}"
                self.map_window.update()

            def click2(x, y):
                self.turtle_item2.showturtle()
                self.turtle_item2.penup()
                self.turtle_item2.goto(x , y)
                self.turtle_item2.shape("triangle")
                self.turtle_item2.color("blue")
                self.turtle_item2.pendown()
                self.point2_value = f"{int(round(int(x)/self.scale, 0))} {int(round(int(y)/self.scale, 0))}"
                self.map_window.update()

            self.map_window.onclick(click1, 1)
            self.map_window.onclick(click2, 3)

        if state == 2: # finish adding
            self.was_clicked = True

            self.map_window.onclick(None, 1)
            self.map_window.onclick(None, 3)

            self.point1.insert(0, self.point1_value)

            value1_split = self.point1_value.split()
            value2_split = self.point2_value.split()

            self.x_1 = int(value1_split[0])
            self.y_1 = int(value1_split[1])

            self.x_2 = int(value2_split[0])

            if self.parallel.get() != "":
                parallel_line = int(self.parallel.get())
                text_list = self.text_area.get(f"{parallel_line}.0", f"{parallel_line}.end")

                self.y_2 = int(value2_split[1])

                equation = text_list.split()[0]
                line_slope_equation = equation.split("*")[0]

                k = float(eval(line_slope_equation))

                self.x_2 = int(round((k**2 * self.x_1 - k * self.y_1 + k * self.y_2 + self.x_2) / (k**2 + 1), 0))
                self.y_2 = int(round(k * (self.x_2 - self.x_1) + self.y_1, 0))

                self.point2.insert(0, f"{self.x_2} {self.y_2}")

            elif self.perpendicular.get() != "":
                perpendicular_line = int(self.perpendicular.get())
                text_list = self.text_area.get(f"{int(perpendicular_line)}.0", f"{int(perpendicular_line)}.end")

                self.y_2 = int(value2_split[1])

                equation = text_list.split()[0]
                line_slope_equation = equation.split("*")[0]

                k = float(eval(line_slope_equation))

                self.x_2 = int(round((k**2 * self.x_2 + k * self.y_1 - k * self.y_2 + self.x_1) / (k**2 + 1), 0))
                self.y_2 = int(round(-1 / k * (self.x_2 - self.x_1) + self.y_1, 0))

                self.point2.insert(0, f"{self.x_2} {self.y_2}")

            else:
                self.point2.insert(0, self.point2_value)
                self.y_2 = int(value2_split[1])

            x_lower_bound = min(self.x_1, self.x_2)
            x_upper_bound = max(self.x_1, self.x_2)

            y_lower_bound = min(self.y_1, self.y_2)
            y_upper_bound = max(self.y_1, self.y_2)

            curve_positive = f"({self.y_1}-{self.y_2})/({self.x_1}-{self.x_2})*x+({self.x_1}*{self.y_2}-{self.x_2}*{self.y_1})/({self.x_1}-{self.x_2})"

            line_point_list = self.GenerateMapPointList(curve_positive, x_lower_bound, x_upper_bound, y_lower_bound, y_upper_bound)
            self.MapDrawer(point_list=line_point_list)

            self.map_window.update()

            self.finished_clicks3.grid_forget()
            self.click_points3.grid(row=1, column=0, columnspan=2, padx=5, sticky="N")

        if state == 3: # done
            for n in self.turtles:
                n.hideturtle()

            for i in range(len(self.turtles)-1):
                del self.turtles[i]

            self.map_window.update()

            if self.parallel_distance.get() != "":
                if self.point1.get() != "" or self.point2.get() != "":
                    raise ValueError("Remove all values from the points!")
                elif self.parallel.get() == "":
                    raise ValueError("Parallel to which line?")
                else:
                    parallel_line = int(self.parallel.get())
                    user_input = self.parallel_distance.get()

                    try:
                        distance_between_lines = int(user_input.split()[0])
                        above_or_below = user_input.split()[1]
                    except:
                        raise ValueError("Specify whether the parallel line is above or below the existing line (+/-), or replace the values.")

                    if above_or_below != "+":
                        if above_or_below != "-":
                            raise ValueError("Specify whether the parallel line is above or below the existing line using (+/-).")

                    text_list = self.text_area.get(f"{int(parallel_line)}.0", f"{int(parallel_line)}.end")

                    equation = text_list.split()[0]
                    line_slope_equation = float(eval(equation.split("*")[0]))

                    text_list_split = text_list.split()

                    x_min = int(text_list_split[4])
                    x_max = int(text_list_split[5])

                    y_min = eval(equation.replace("x", f"{x_min}"))
                    y_max = eval(equation.replace("x", f"{x_max}"))

                    normal_min_slope = -1 / line_slope_equation
                    normal_min_angle = atan(normal_min_slope)

                    delta_x = distance_between_lines * cos(normal_min_angle)
                    delta_y = distance_between_lines * sin(abs(normal_min_angle))

                    if normal_min_slope < 0:
                        if above_or_below == "+":
                            new_x_min = x_min - delta_x
                            new_x_max = x_max - delta_x
                            new_y_min = y_min + delta_y
                            new_y_max = y_max + delta_y
                        elif above_or_below == "-":
                            new_x_min = x_min + delta_x
                            new_x_max = x_max + delta_x
                            new_y_min = y_min - delta_y
                            new_y_max = y_max - delta_y

                    elif normal_min_slope > 0:
                        if above_or_below == "+":
                            new_x_min = x_min + delta_x
                            new_x_max = x_max + delta_x
                            new_y_min = y_min + delta_y
                            new_y_max = y_max + delta_y
                        elif above_or_below == "-":
                            new_x_min = x_min - delta_x
                            new_x_max = x_max - delta_x
                            new_y_min = y_min - delta_y
                            new_y_max = y_max - delta_y

                    new_x_min = int(round(new_x_min, 0))
                    new_x_max = int(round(new_x_max, 0))
                    new_y_min = int(round(new_y_min, 0))
                    new_y_max = int(round(new_y_max, 0))

                    self.point1.insert(0, f"{new_x_min} {new_y_min}")
                    self.point2.insert(0, f"{new_x_max} {new_y_max}")

            point1_split = self.point1.get().split()
            point2_split = self.point2.get().split()

            self.x_1 = int(point1_split[0])
            self.y_1 = int(point1_split[1])

            self.x_2 = int(point2_split[0])
            self.y_2 = int(point2_split[1])

            self.was_clicked = False

            equation = f"({self.y_1}-{self.y_2})/({self.x_1}-{self.x_2})*x+({self.x_1}*{self.y_2}-{self.x_2}*{self.y_1})/({self.x_1}-{self.x_2}) - ({self.x_1}-{self.x_2})/({self.y_1}-{self.y_2})*y-({self.x_1}*{self.y_2}-{self.x_2}*{self.y_1})/({self.y_1}-{self.y_2}) -"
            thickness = self.line_thickness.get()

            if self.x_2 >= self.x_1:
                if self.y_2 >= self.y_1:
                    self.text_area.insert(END, f"{equation} {self.x_1} {self.x_2} {self.y_1} {self.y_2} {thickness}\n")
                else:
                    self.text_area.insert(END, f"{equation} {self.x_1} {self.x_2} {self.y_2} {self.y_1} {thickness}\n")
            else:
                if self.y_2 >= self.y_1:
                    self.text_area.insert(END, f"{equation} {self.x_2} {self.x_1} {self.y_1} {self.y_2} {thickness}\n")
                else:
                    self.text_area.insert(END, f"{equation} {self.x_2} {self.x_1} {self.y_2} {self.y_1} {thickness}\n")

            self.CreateBackup()

        if state == 4: # delete
            self.point1.delete(0, END)
            self.point2.delete(0, END)
            self.line_thickness.delete(0, END)

    def Arc(self):
        self.window2 = Tk()
        """
        if platform == "linux" or platform == "linux2":
            self.ikkuna2.geometry('386x417')
        elif platform == "win32":
            self.ikkuna2.geometry('365x430')
        """
        self.window2.resizable(False, False)
        self.window2.title("Arc")
        self.window2.configure(bg="#B7AAA7")

        self.frame4 = Frame(self.window2, bg="#BC9186", width=24, borderwidth=10)

        self.text_x_0 = Label(self.window2, text="Center point x", font=self.font_bold, width=16, borderwidth=3, bg="#B7AAA7")
        self.text_y_0 = Label(self.window2, text="Center point y", font=self.font_bold, width=16, borderwidth=3, bg="#B7AAA7")
        self.text_radius = Label(self.window2, text="Radius²", font=self.font_bold, width=15, borderwidth=3, bg="#B7AAA7")
        self.text_x_min = Label(self.window2, text="x-min", font=self.font_bold, width=10, borderwidth=3, bg="#B7AAA7")
        self.text_x_max = Label(self.window2, text="x-max", font=self.font_bold, width=10, borderwidth=3, bg="#B7AAA7")
        self.text_y_min = Label(self.window2, text="y-min", font=self.font_bold, width=10, borderwidth=3, bg="#B7AAA7")
        self.text_y_max = Label(self.window2, text="y-max", font=self.font_bold, width=10, borderwidth=3, bg="#B7AAA7")
        self.text_circle_thickness = Label(self.window2, text=" Thickness r", font=self.font_bold, width=15, borderwidth=3, bg="#B7AAA7")
        self.text_line_1 = Label(self.frame4, text="Line 1 (i)", font=self.font_bold, width=13, borderwidth=3, bg="#BC9186")
        self.text_line_2 = Label(self.frame4, text="Line 2 (i)", font=self.font_bold, width=13, borderwidth=3, bg="#BC9186")
        self.text_point = Label(self.frame4, text="Point (x y)", font=self.font_bold, width=13, borderwidth=3, bg="#BC9186")
        self.text_condition_x = Label(self.frame4, text="Condition (x-range)", font=self.font_bold, width=22, borderwidth=3, bg="#BC9186")
        self.text_condition_y = Label(self.frame4, text="Condition (y-range)", font=self.font_bold, width=22, borderwidth=3, bg="#BC9186")

        self.x_0 = Entry(self.window2, font=self.font_italic, width=5, borderwidth=3)
        self.y_0 = Entry(self.window2, font=self.font_italic, width=5, borderwidth=3)
        self.radius = Entry(self.window2, font=self.font_italic, width=5, borderwidth=3)
        self.x_min = Entry(self.window2, font=self.font_italic, width=5, borderwidth=3)
        self.x_maximum = Entry(self.window2, font=self.font_italic, width=5, borderwidth=3)
        self.y_min = Entry(self.window2, font=self.font_italic, width=5, borderwidth=3)
        self.y_maximum = Entry(self.window2, font=self.font_italic, width=5, borderwidth=3)
        self.circle_thickness = Entry(self.window2, font=self.font_italic, width=5, borderwidth=3)
        self.line_1 = Entry(self.frame4, font=self.font_italic, width=5, borderwidth=3)
        self.line_2 = Entry(self.frame4, font=self.font_italic, width=5, borderwidth=3)
        self.point = Entry(self.frame4, font=self.font_italic, width=5, borderwidth=3)
        self.condition_x = Entry(self.frame4, font=self.font_italic, width=5, borderwidth=3)
        self.condition_y = Entry(self.frame4, font=self.font_italic, width=5, borderwidth=3)

        self.done = Button(self.window2, text="Done", command=self.ArcStep, font=self.font_bold, width=19, borderwidth=3, bg="gray", foreground="blue")
        self.paint_area = Button(self.frame4, text="Paint area", command=lambda: self.ArcCalculation(1), font=self.font_bold, width=19, borderwidth=3, bg="gray", foreground="green")
        self.paint_boundaries = Button(self.frame4, text="Paint boundaries", command=lambda: self.ArcCalculation(2), font=self.font_bold, width=19, borderwidth=3, bg="gray", foreground="orange")

        self.done.grid(row=0, column=0, columnspan=2, pady=5, padx=5, sticky="N")
        self.text_x_0.grid(row=1, column=0, sticky="N")
        self.x_0.grid(row=1, column=1, sticky="N")
        self.text_y_0.grid(row=2, column=0, sticky="N")
        self.y_0.grid(row=2, column=1, sticky="N")
        self.text_radius.grid(row=3, column=0, sticky="N")
        self.radius.grid(row=3, column=1, sticky="N")
        self.text_x_min.grid(row=4, column=0, sticky="N")
        self.x_min.grid(row=4, column=1, sticky="N")
        self.text_x_max.grid(row=5, column=0, sticky="N")
        self.x_maximum.grid(row=5, column=1, sticky="N")
        self.text_y_min.grid(row=6, column=0, sticky="N")
        self.y_min.grid(row=6, column=1, sticky="N")
        self.text_y_max.grid(row=7, column=0, sticky="N")
        self.y_maximum.grid(row=7, column=1, sticky="N")
        self.text_circle_thickness.grid(row=8, column=0, sticky="N")
        self.circle_thickness.grid(row=8, column=1, sticky="N")

        self.frame4.grid(row=9, column=0, columnspan=2, padx=5, pady=5, sticky="N")
        self.text_line_1.grid(row=0, column=0, sticky="NW")
        self.line_1.grid(row=0, column=1, sticky="NE")
        self.text_line_2.grid(row=1, column=0, sticky="NW")
        self.line_2.grid(row=1, column=1, sticky="NE")
        self.text_point.grid(row=2, column=0, sticky="NW")
        self.point.grid(row=2, column=1, sticky="NE")
        self.text_condition_x.grid(row=3, column=0, sticky="NW")
        self.condition_x.grid(row=3, column=1, sticky="NE")
        self.text_condition_y.grid(row=4, column=0, sticky="NW")
        self.condition_y.grid(row=4, column=1, sticky="NE")
        self.paint_area.grid(row=5, column=0, columnspan=2, pady=5, sticky="N")
        self.paint_boundaries.grid(row=6, column=0, columnspan=2, sticky="N")

        self.window2.mainloop()

    def ArcStep(self):
        try: self.painting_drawer.clear()
        except: None

        if self.line_1.get() != "":
            line1 = int(self.line_1.get())
            line2 = int(self.line_2.get())
            point = self.point.get().split()
            condition_x = self.condition_x.get()
            condition_y = self.condition_y.get()

            line_row1 = self.text_area.get(f"{line1}.0", f"{line1}.end").split()
            line_row2 = self.text_area.get(f"{line2}.0", f"{line2}.end").split()

            equation_line1 = line_row1[0].split("*x+")
            equation_line2 = line_row2[0].split("*x+")

            k_1 = eval(equation_line1[0])
            b_1 = eval(equation_line1[1])

            k_2 = eval(equation_line2[0])
            b_2 = eval(equation_line2[1])

            x_min_1 = int(line_row1[4])
            x_max_1 = int(line_row1[5])

            x_min_2 = int(line_row2[4])
            x_max_2 = int(line_row2[5])

            y_min_1 = int(line_row1[6])
            y_max_1 = int(line_row1[7])

            y_min_2 = int(line_row2[6])
            y_max_2 = int(line_row2[7])

            x_1 = int(point[0])
            y_1 = int(point[1])

            if k_1*x_1+b_1 == y_1:
                x_0 = x_1 - (k_1 * (k_2 * x_1 + b_2 - y_1)) / (sqrt((1 + (k_2)**2) * (1 + (k_1)**2)) + (1 + k_2 * k_1))
                y_0 = y_1 + (k_2 * x_1 + b_2 - y_1) / (sqrt((1 + (k_2)**2) * (1 + (k_1)**2)) + (1 + k_2 * k_1))
                if not eval(condition_x.replace("x", f"{x_0}")) or not eval(condition_y.replace("y", f"{y_0}")):
                    x_0 = x_1 + (k_1 * (k_2 * x_1 + b_2 - y_1)) / (sqrt((1 + (k_2)**2) * (1 + (k_1)**2)) - (1 + k_2 * k_1))
                    y_0 = y_1 - (k_2 * x_1 + b_2 - y_1) / (sqrt((1 + (k_2)**2) * (1 + (k_1)**2)) - (1 + k_2 * k_1))
            else:
                x_0 = x_1 - (k_2 * (k_1 * x_1 + b_1 - y_1)) / (sqrt((1 + (k_1)**2) * (1 + (k_2)**2)) + (1 + k_1 * k_2))
                y_0 = y_1 + (k_1 * x_1 + b_1 - y_1) / (sqrt((1 + (k_1)**2) * (1 + (k_2)**2)) + (1 + k_1 * k_2))
                if not eval(condition_x.replace("x", f"{x_0}")) or not eval(condition_y.replace("y", f"{y_0}")):
                    x_0 = x_1 + (k_2 * (k_1 * x_1 + b_1 - y_1)) / (sqrt((1 + (k_1)**2) * (1 + (k_2)**2)) - (1 + k_1 * k_2))
                    y_0 = y_1 - (k_1 * x_1 + b_1 - y_1) / (sqrt((1 + (k_1)**2) * (1 + (k_2)**2)) - (1 + k_1 * k_2))

            x_0 = int(round(x_0, 0))
            y_0 = int(round(y_0, 0))

            radius = round((x_0 - x_1)**2 + (y_0 - y_1)**2, 6)

            first_point_x_1, first_point_y_1, second_point_x_1, second_point_y_1 = HelperFunctions.DefineLineEndpoints(
                self, k_1, x_min_1, y_min_1, x_max_1, y_max_1)
            first_point_x_2, first_point_y_2, second_point_x_2, second_point_y_2 = HelperFunctions.DefineLineEndpoints(
                self, k_2, x_min_2, y_min_2, x_max_2, y_max_2)

            #if self.x_min.get() == "" or self.y_min.get() == "":
            if k_2*x_1+b_2 == y_1:
                new_output, x_2 = HelperFunctions.NewOutput(
                    self, x_0, y_0, k_1, b_1, first_point_x_1, first_point_y_1, second_point_x_1, second_point_y_1, line_row1)

                self.text_area.delete(f"{line1}.0", f"{line1}.end")
                self.text_area.insert(f"{line1}.0", new_output)
            else:
                new_output, x_2 = HelperFunctions.NewOutput(
                    self, x_0, y_0, k_2, b_2, first_point_x_2, first_point_y_2, second_point_x_2, second_point_y_2, line_row2)

                self.text_area.delete(f"{line2}.0", f"{line2}.end")
                self.text_area.insert(f"{line2}.0", new_output)

                #x_min = min(x_1, x_2)
                #x_maximum = max(x_1, x_2)

            #else:
            x_min = int(self.x_min.get())
            x_maximum = int(self.x_maximum.get())

        elif self.x_0.get() != "":
            x_0 = self.x_0.get()
            y_0 = self.y_0.get()
            radius = self.radius.get()
            x_min = int(self.x_min.get())
            x_maximum = int(self.x_maximum.get())

        try:
            y_min = int(self.y_min.get())
            y_maximum = int(self.y_maximum.get())
            thickness = self.circle_thickness.get()
        except:
            raise ValueError("Check the entered values!")

        curve_positive = f"{y_0}+sqrt({radius}-(x-{x_0})*(x-{x_0}))"
        curve_negative = f"{y_0}-sqrt({radius}-(x-{x_0})*(x-{x_0}))"
        inverse_positive = f"{x_0}+sqrt({radius}-(y-{y_0})*(y-{y_0}))"
        inverse_negative = f"{x_0}-sqrt({radius}-(y-{y_0})*(y-{y_0}))"

        equation = f"{curve_positive} {curve_negative} {inverse_positive} {inverse_negative}"

        self.text_area.insert(END, f"{equation} {x_min} {x_maximum} {y_min} {y_maximum} {thickness}\n")

        self.CreateBackup()

        arc_point_list = []

        arc_point_list = self.GenerateMapPointList(curve_positive, x_min, x_maximum, y_min, y_maximum)
        self.MapDrawer(point_list=arc_point_list)

        arc_point_list = self.GenerateMapPointList(curve_negative, x_min, x_maximum, y_min, y_maximum)
        self.MapDrawer(point_list=arc_point_list)

    def ArcCalculation(self, state):
        try: self.painting_drawer.clear()
        except: None

        self.painting_drawer = turtle.Turtle()
        self.painting_drawer.color("red")
        self.painting_drawer.width(2)
        self.painting_drawer.hideturtle()
        self.painting_drawer.penup()

        def ToTurtleCoordinates(x, y):
            height_value = self.map_window.window_height()
            width_value = self.map_window.window_width()
            return x - (width_value / 2), (height_value / 2) - y

        def OnClick(x, y):
            global start_x, start_y
            start_x, start_y = x, y
            #start_x, start_y = ToTurtleCoordinates(x, y)
            self.painting_drawer.goto(x, y)

        def OnDrag(event):
            global x, y
            x, y = ToTurtleCoordinates(event.x, event.y)
            self.painting_drawer.clear()
            self.painting_drawer.goto(x, y)
            self.painting_drawer.pendown()
            self.painting_drawer.goto(start_x, y)
            self.painting_drawer.goto(start_x, start_y)
            self.painting_drawer.goto(x, start_y)
            self.painting_drawer.goto(x, y)
            self.map_window.update()

        def OnRelease(event):
            self.painting_drawer.penup()

            painting_yx = int(round(max(x, start_x) / self.scale, 0))
            painting_ax = int(round(min(x, start_x) / self.scale, 0))

            painting_yy = int(round(max(y, start_y) / self.scale, 0))
            painting_ay = int(round(min(y, start_y) / self.scale, 0))

            if state == 2:
                self.condition_x.delete(0, END)
                self.condition_x.insert(0, f"{painting_ax}<x<{painting_yx}")

                self.condition_y.delete(0, END)
                self.condition_y.insert(0, f"{painting_ay}<y<{painting_yy}")
            else:
                self.x_min.delete(0, END)
                self.x_min.insert(0, painting_ax)

                self.x_maximum.delete(0, END)
                self.x_maximum.insert(0, painting_yx)

                self.y_min.delete(0, END)
                self.y_min.insert(0, painting_ay)

                self.y_maximum.delete(0, END)
                self.y_maximum.insert(0, painting_yy)

        self.map_window.onscreenclick(OnClick)

        canvas = self.map_window.getcanvas()
        canvas.bind("<B1-Motion>", OnDrag)
        canvas.bind("<ButtonRelease-1>", OnRelease)

    def InterpolationPolynomial(self):
        self.window5 = Tk()
        self.window5.title("Interpolation polynomial")
        self.window5.configure(bg="#B7AAA7")
        self.window5.resizable(False, False)

        self.click_points5 = Button(self.window5, text="Add points", command=lambda: self.InterpolationPolynomialStep(1), font=self.font_bold, width=24, borderwidth=3, bg="gray")
        self.finished_clicks5 = Button(self.window5, text="Finish adding", command=lambda: self.InterpolationPolynomialStep(2), font=self.font_bold, width=24, borderwidth=3, bg="gray")
        self.done5 = Button(self.window5, text="Done", command=lambda: self.InterpolationPolynomialStep(3), font=self.font_bold, width=24, borderwidth=3, bg="gray", foreground="blue")
        self.try_again5 = Button(self.window5, text="Try again", command=lambda: self.InterpolationPolynomialStep(4), font=self.font_bold, width=24, borderwidth=3, bg="gray", foreground="red")
        self.change_sign_button5 = Button(self.window5, text="Repair", command=lambda: self.InterpolationPolynomialStep(5), font=self.font_bold, width=24, borderwidth=3, bg="gray")

        self.change_sign_instruction5 = Label(self.window5, text="     Index", font=self.font_bold, width=12, borderwidth=3, bg="#B7AAA7")
        self.change_sign_entry5 = Entry(self.window5, font=self.font_italic, borderwidth=3)

        self.thickness_label5 = Label(self.window5, text="  Thickness (d)", font=self.font_bold, width=16, borderwidth=3, bg="#B7AAA7")
        self.thickness5 = Entry(self.window5, font=self.font_italic, width=11, borderwidth=3)

        if platform == "linux" or platform == "linux2":
            self.change_sign_entry5.configure(width=12)
        elif platform == "win32":
            self.change_sign_entry5.configure(width=11)

        self.done5.grid(row=0, column=0, columnspan=2, pady=5, padx=5, sticky="N")
        self.click_points5.grid(row=1, column=0, columnspan=2, padx=5, sticky="N")
        self.try_again5.grid(row=2, column=0, columnspan=2, pady=5, padx=5, sticky="N")
        self.change_sign_instruction5.grid(row=3, column=0, padx=5, sticky="SE")
        self.change_sign_entry5.grid(row=3, column=1, padx=5, sticky="N")
        self.change_sign_button5.grid(row=4, column=0, columnspan=2, pady=5, padx=5, sticky="N")
        self.thickness_label5.grid(row=5, column=0, pady=5, padx=5, sticky="N")
        self.thickness5.grid(row=5, column=1, columnspan=2, pady=5, padx=5, sticky="N")

        self.window5.mainloop()

    def InterpolationPolynomialStep(self, state):
        if state == 1: # "Click points"
            self.click_points5.grid_forget()
            self.finished_clicks5.grid(row=1, column=0, columnspan=2, padx=5, sticky="N")

            self.points5 = []

            def click(x, y):
                self.click_number += 1
                turtle_item = turtle.Turtle()
                turtle_item.penup()
                turtle_item.goto(x, y)
                turtle_item.shape("triangle")
                turtle_item.color("lightgreen")
                turtle_item.write(self.click_number, font=self.font_small_italic)
                turtle_item.pendown()
                self.turtles5.append(turtle_item)
                point_value = f"{int(round(int(x) / self.scale, 0))} {int(round(int(y) / self.scale, 0))}"

                self.points5.append(point_value)

                self.map_window.update()

            self.map_window.onclick(click, 1)

        if state == 2: # "Finished clicks"
            self.map_window.onclick(None, 1)

            self.finished_clicks5.grid_forget()
            self.click_points5.grid(row=1, column=0, columnspan=2, padx=5, sticky="N")

            self.click_number = 0

            self.x_list = []
            self.y_list = []

            for point in self.points5:
                split_text = point.split()
                self.x_list.append(float(split_text[0]))
                self.y_list.append(float(split_text[1]))

            self.derivatives = []

            for index in range(len(self.x_list)):
                try:
                    if index == 0:
                        derivative = (self.y_list[index] - self.y_list[index + 1]) / (self.x_list[index] - self.x_list[index + 1])
                    elif index == len(self.x_list)-1:
                        derivative = (self.y_list[index - 1] - self.y_list[index]) / (self.x_list[index - 1] - self.x_list[index])
                    else:
                        derivative = (self.y_list[index - 1] - self.y_list[index + 1]) / (self.x_list[index - 1] - self.x_list[index + 1])
                except ZeroDivisionError:
                    derivative = 10**6

                self.derivatives.append(derivative)

            x_min = min(self.x_list)
            x_max = max(self.x_list)

            self.hermite_polynomials = []

            for i in range(len(self.x_list) - 1):
                broken = False

                x_1 = self.x_list[i]
                x_2 = self.x_list[i + 1]

                if x_1 == x_2:
                    x_1 += 1

                y_1 = self.y_list[i]
                y_2 = self.y_list[i + 1]

                if y_1 == y_2:
                    y_1 += 1

                d_1 = self.derivatives[i]
                d_2 = self.derivatives[i + 1]

                if abs(d_1) <= 1 or abs(d_2) <= 1:
                    type = 1
                    bound_1, bound_2, bound_value_1, bound_value_2, bound_derivative_1, bound_derivative_2 = self.CalculateIntervalBounds(x_1, x_2, y_1, y_2, d_1, d_2)

                else:
                    type = -1

                    try:
                        d_1 = 1 / d_1
                    except ZeroDivisionError:
                        d_1 = 10 ** 6
                    try:
                        d_2 = 1 / d_2
                    except ZeroDivisionError:
                        d_2 = 10 ** 6

                    bound_1, bound_2, bound_value_1, bound_value_2, bound_derivative_1, bound_derivative_2 = self.CalculateIntervalBounds(
                        y_1, y_2, x_1, x_2, d_1, d_2)

                a, b, c, d = self.InterpolationPolynomialCoefficients(bound_1, bound_2, bound_value_1, bound_value_2, bound_derivative_1, bound_derivative_2)

                second_derivative = f"6*({a})*M+({b})"

                for variable in range(int(bound_1), int(bound_2)):
                    second_derivative_value = eval(second_derivative.replace("M", str(variable)))
                    if abs(second_derivative_value) > 4:
                        broken = True
                        break

                if broken:
                    polynomial = self.RepairPolynomial(type, i)[0]
                else:
                    if type == 1:
                        polynomial = f"({a})*x**3+({b})*x**2+({c})*x+({d})"
                    else:
                        polynomial = f"({a})*y**3+({b})*y**2+({c})*y+({d})"

                self.hermite_polynomials.append([polynomial, type, bound_1, bound_2])

            self.hermite_expressions = []

            self.DrawInterpolationPolynomials()

            self.last_x_list5 = self.x_list

        if state == 3: # "Done"
            thickness = self.thickness5.get()

            if thickness == "":
                raise ValueError("Remember the thickness (d)!")

            for _polynomi in range(len(self.x_list) - 1):
                bound_1 = int(self.hermite_polynomials[_polynomi][2])
                bound_2 = int(self.hermite_polynomials[_polynomi][3])

                if self.hermite_polynomials[_polynomi][1] == 1:
                    self.hermite_expressions.append(f"{self.hermite_polynomials[_polynomi][0]} - - - {bound_1} {bound_2} - - {thickness}")
                else:
                    self.hermite_expressions.append(f"- - {self.hermite_polynomials[_polynomi][0]} - - - {bound_1} {bound_2} {thickness}")

            for expression in self.hermite_expressions:
                self.text_area.insert(END, f"{expression}\n")

            for turtle_item in self.turtles5:
                turtle_item.reset()
                turtle_item.clear()

            self.turtles5 = []

            self.CreateBackup()

        if state == 4: # "Uusi yritys"
            try:
                for n in range(len(self.last_x_list5)):
                    self.turtles5[-1].hideturtle()
                    self.turtles5[-1].clear()
                    del self.turtles5[-1]

                for n in range(len(self.hermite_polynomials)):
                    self.drawers[-1].clear()
                    del self.drawers[-1]

                self.last_x_list5 = None
                self.click_number = 0
            except:
                raise ValueError("Only the most recent one can be deleted!")

            self.map_window.update()

        if state == 5: # "Repair"
            try:
                index = int(self.change_sign_entry5.get()) - 1
            except:
                raise ValueError("For which curve should the sign be changed? (polynomial 1, 2, 3, etc.)")

            polynomial = self.hermite_polynomials[index][0]
            type = self.hermite_polynomials[index][1]

            self.hermite_polynomials[index] = self.RepairPolynomial(type, index)

            for n in range(len(self.hermite_polynomials)):
                self.drawers[-1].clear()
                del self.drawers[-1]

            self.DrawInterpolationPolynomials()

    def InterpolationPolynomialCoefficients(self, bound_1, bound_2, bound_value_1, bound_value_2, bound_derivative_1, bound_derivative_2): # Returns the polynomial coefficients

        """The following system of equations has been solved in matrix form:
           [[bound_1**3,   bound_1**2,   bound_1, 1, bound_value_1],
            [bound_2**3,   bound_2**2,   bound_2, 1, bound_value_2],
            [3*bound_1**2, 2*bound_1,    1,      0, bound_derivative_1],
            [3*bound_2**2, 2*bound_2,    1,      0, bound_derivative_2]]

            This is solved by HelperFunctions.SolveLinearSystem()"""

        a = (bound_1 * bound_derivative_1 + bound_1 * bound_derivative_2 - bound_2 * bound_derivative_1 - bound_2 * bound_derivative_2 - 2 * bound_value_1 + 2 * bound_value_2) / \
            (bound_1 ** 3 - 3 * bound_1 ** 2 * bound_2 + 3 * bound_1 * bound_2 ** 2 - bound_2 ** 3)
        b = (-bound_1 ** 2 * bound_derivative_1 - 2 * bound_1 ** 2 * bound_derivative_2 - bound_1 * bound_2 * bound_derivative_1 + bound_1 * bound_2 * bound_derivative_2 + 3 * bound_1 * bound_value_1 - 3 * bound_1 * bound_value_2 + 2 * bound_2 ** 2 * bound_derivative_1 + bound_2 ** 2 * bound_derivative_2 + 3 * bound_2 * bound_value_1 - 3 * bound_2 * bound_value_2) / \
            (bound_1 ** 3 - 3 * bound_1 ** 2 * bound_2 + 3 * bound_1 * bound_2 ** 2 - bound_2 ** 3)
        c = (bound_1 ** 3 * bound_derivative_2 + 2 * bound_1 ** 2 * bound_2 * bound_derivative_1 + bound_1 ** 2 * bound_2 * bound_derivative_2 - bound_1 * bound_2 ** 2 * bound_derivative_1 - 2 * bound_1 * bound_2 ** 2 * bound_derivative_2 - 6 * bound_1 * bound_2 * bound_value_1 + 6 * bound_1 * bound_2 * bound_value_2 - bound_2 ** 3 * bound_derivative_1) / \
            (bound_1 ** 3 - 3 * bound_1 ** 2 * bound_2 + 3 * bound_1 * bound_2 ** 2 - bound_2 ** 3)
        d = (-bound_1 ** 3 * bound_2 * bound_derivative_2 + bound_1 ** 3 * bound_value_2 - bound_1 ** 2 * bound_2 ** 2 * bound_derivative_1 + bound_1 ** 2 * bound_2 ** 2 * bound_derivative_2 - 3 * bound_1 ** 2 * bound_2 * bound_value_2 + bound_1 * bound_2 ** 3 * bound_derivative_1 + 3 * bound_1 * bound_2 ** 2 * bound_value_1 - bound_2 ** 3 * bound_value_1) / \
            (bound_1 ** 3 - 3 * bound_1 ** 2 * bound_2 + 3 * bound_1 * bound_2 ** 2 - bound_2 ** 3)

        return a, b, c, d

    def DrawInterpolationPolynomials(self): # Creates a point list for drawing in the map window
        for polynomial in self.hermite_polynomials:
            expression = polynomial[0]
            lower_bound = int(polynomial[2])
            upper_bound = int(polynomial[3])

            hermite_point_list = self.GenerateMapPointList(expression, lower_bound, upper_bound, "-", "-")

            self.MapDrawer(point_list=hermite_point_list)

    def RepairPolynomial(self, type, index): # Repairs a broken polynomial by returning the corrected polynomial and its bounds
        x_1 = self.x_list[index]
        x_2 = self.x_list[index + 1]

        if x_1 == x_2:
            x_1 += 1

        y_1 = self.y_list[index]
        y_2 = self.y_list[index + 1]

        if y_1 == y_2:
            y_1 += 1

        if type == 1:
            try:
                d_1 = 1 / self.derivatives[index]
            except ZeroDivisionError:
                d_1 = 10 ** 6
            try:
                d_2 = 1 / self.derivatives[index + 1]
            except ZeroDivisionError:
                d_2 = 10 ** 6

            bound_1, bound_2, bound_value_1, bound_value_2, bound_derivative_1, bound_derivative_2 = self.CalculateIntervalBounds(y_1, y_2, x_1, x_2, d_1, d_2)

            a, b, c, d = self.InterpolationPolynomialCoefficients(bound_1, bound_2, bound_value_1, bound_value_2, bound_derivative_1, bound_derivative_2)

            return ([f"({a})*y**3+({b})*y**2+({c})*y+({d})", -1, bound_1, bound_2])

        else:
            d_1 = self.derivatives[index]
            d_2 = self.derivatives[index + 1]

            bound_1, bound_2, bound_value_1, bound_value_2, bound_derivative_1, bound_derivative_2 = self.CalculateIntervalBounds(x_1, x_2, y_1, y_2, d_1, d_2)

            a, b, c, d = self.InterpolationPolynomialCoefficients(bound_1, bound_2, bound_value_1, bound_value_2, bound_derivative_1, bound_derivative_2)

            return ([f"({a})*x**3+({b})*x**2+({c})*x+({d})", 1, bound_1, bound_2])

    def CalculateIntervalBounds(self, first_a, first_b, second_a, second_b, derivative_a, derivative_b): # Determines the order of the interval endpoints
        if first_b > first_a:
            bound_1 = first_a
            bound_2 = first_b
            bound_value_1 = second_a
            bound_value_2 = second_b
            bound_derivative_1 = derivative_a
            bound_derivative_2 = derivative_b
        else:
            bound_1 = first_b
            bound_2 = first_a
            bound_value_1 = second_b
            bound_value_2 = second_a
            bound_derivative_1 = derivative_b
            bound_derivative_2 = derivative_a

        return bound_1, bound_2, bound_value_1, bound_value_2, bound_derivative_1, bound_derivative_2

    def Map(self):
        self.map_window = turtle.Screen()
        self.map_window.title("Map window")
        turtle.TurtleScreen._RUNNING = True
        self.map_window.setup(width=1280, height=1280)
        self.map_window.bgpic(self.map_file)
        self.map_window.tracer(0)

        try:
            if self.scaling.get() != "":
                self.scale = float(self.scaling.get())
        except:
            None

        # x-axis:
        main_x_axis = turtle.Turtle()
        main_x_axis.penup()
        main_x_axis.width(2)
        main_x_axis.goto(x=0, y=-1000)
        main_x_axis.pendown()
        main_x_axis.goto(x=0, y=1000)

        # Other x-axes:
        for other_x_a in range(-200, 200, 10):
            if other_x_a == 0:
                continue
            other_x_axes = turtle.Turtle()
            other_x_axes.penup()
            other_x_axes.hideturtle()
            other_x_axes.color("gray")
            other_x_axes.goto(x=other_x_a*self.scale*2, y=-1000)
            other_x_axes.pendown()
            other_x_axes.goto(x=other_x_a*self.scale*2, y=1000)

        # y-axis:
        main_y_axis = turtle.Turtle()
        main_y_axis.penup()
        main_y_axis.hideturtle()
        main_y_axis.width(2)
        main_y_axis.goto(x=-1000, y=0)
        main_y_axis.pendown()
        main_y_axis.goto(x=1000, y=0)

        # Other y-axes:
        for other_y_a in range(-200, 200, 10):
            if other_y_a == 0:
                continue
            other_y_axes = turtle.Turtle()
            other_y_axes.penup()
            other_y_axes.hideturtle()
            other_y_axes.color("gray")
            other_y_axes.goto(x=-1000, y=other_y_a * self.scale*2)
            other_y_axes.pendown()
            other_y_axes.goto(x=1000, y=other_y_a * self.scale*2)

        # x-axis values:
        for x_axis_values in range(-400, 400, 40):
            if x_axis_values == 0:
                continue
            x_value = turtle.Turtle()
            x_value.penup()
            x_value.hideturtle()
            x_value.goto(x=x_axis_values * self.scale + 3, y=0)
            x_value.write(x_axis_values, font=("Courier New", 12, "bold"))

        # y-axis values:
        for y_axis_values in range(-400, 400, 40):
            y_value = turtle.Turtle()
            y_value.penup()
            y_value.hideturtle()
            y_value.goto(x=3, y=y_axis_values * self.scale)
            y_value.write(y_axis_values, font=("Courier New", 12, "bold"))

        self.map_window.update()
        self.map_window.mainloop()

    def GenerateMapPointList(self, curve, variable_lower, variable_upper, value_lower, value_upper): # "ar" = lower bound, "yr" = upper bound
        point_list = []

        if "y" in [*curve]:
            replaceable = "y"
        else:
            replaceable = "x"

        for variable in range(variable_lower, variable_upper + 1):
            try:
                value = eval(curve.replace(replaceable, f"({variable})"))
            except ValueError:
                continue

            if value_lower != "-" and value_upper != "-":
                if value > value_upper or value < value_lower:
                    continue
            if replaceable == "x":
                point_list.append([self.scale * variable, self.scale * value])
            else:
                point_list.append([self.scale * value, self.scale * variable])

        return point_list

    def MapDrawer(self, point_list, color_value="red"):
        self.line_drawer = turtle.Turtle()
        self.line_drawer.width(10)
        self.line_drawer.hideturtle()
        self.line_drawer.color(color_value)
        self.line_drawer.penup()

        for number, index in enumerate(point_list):
            if index == point_list[0]:
                self.line_drawer.goto(point_list[0])
                self.line_drawer.pendown()
            else:
                self.line_drawer.goto(index[0], index[1])

        self.map_window.update()

        self.drawers.append(self.line_drawer)

    def RefreshMap(self):
        for drawer in self.drawers:
            drawer.clear()

        self.drawers = []

        data = self.text_area.get("1.0", "end-1c").split("\n")

        if data[-1] == "":
            del data[-1]

        for curve in data:
            components = curve.split()

            curve_positive = components[0]
            curve_negative = components[1]
            inverse_positive = components[2]
            inverse_negative = components[3]
            x_lower_bound = components[4]
            x_upper_bound = components[5]
            y_lower_bound = components[6]
            y_upper_bound = components[7]

            curve_segments = [*curve_positive] + [*curve_negative]

            if "/" in curve_segments: # line
                line_point_list = self.GenerateMapPointList(curve_positive, int(x_lower_bound), int(x_upper_bound), int(y_lower_bound), int(y_upper_bound))
                self.MapDrawer(point_list=line_point_list)

            elif "s" in curve_segments: # arc
                arc_point_list = self.GenerateMapPointList(curve_positive, int(x_lower_bound), int(x_upper_bound), int(y_lower_bound), int(y_upper_bound))
                self.MapDrawer(point_list=arc_point_list)
                arc_point_list = self.GenerateMapPointList(curve_negative, int(x_lower_bound), int(x_upper_bound), int(y_lower_bound), int(y_upper_bound))
                self.MapDrawer(point_list=arc_point_list)

            else: # interpolation polynomial
                #print(curve_segments)
                if curve_positive == "-":
                    hermite_point_list = self.GenerateMapPointList(inverse_positive, int(y_lower_bound), int(y_upper_bound), x_lower_bound, x_upper_bound)
                    self.MapDrawer(point_list=hermite_point_list)
                else:
                    hermite_point_list = self.GenerateMapPointList(curve_positive, int(x_lower_bound), int(x_upper_bound), y_lower_bound, y_upper_bound)
                    self.MapDrawer(point_list=hermite_point_list)

    def CreateBackup(self):
        backup_data = self.text_area.get("1.0", "end-1c")
        with open(self.backup, "w") as f:
            f.write(backup_data)

class HelperFunctions():
    def DefineLineEndpoints(self, k, x_min, y_min, x_max, y_max):
        if k > 0:
            first_point_x = x_min
            first_point_y = y_min
            second_point_x = x_max
            second_point_y = y_max
        else:
            first_point_x = x_min
            first_point_y = y_max
            second_point_x = x_max
            second_point_y = y_min

        return first_point_x, first_point_y, second_point_x, second_point_y

    def NewOutput(self, x_0, y_0, k, b, first_point_x_1, first_point_y_1, second_point_x_1, second_point_y_1, line_row):

        x_2 = int(round((x_0 - k * (b - y_0)) / (k ** 2 + 1), 0))
        y_2 = int(round(k * x_2 + b, 0))

        distance_to_first_point = dist((x_2, y_2), (first_point_x_1, first_point_y_1))
        distance_to_second_point = dist((x_2, y_2), (second_point_x_1, second_point_y_1))

        row = line_row.split()

        updated_point_x = x_2
        updated_point_y = y_2

        if distance_to_first_point < distance_to_second_point:
            comparison_x = second_point_x_1
            comparison_y = second_point_y_1
        else:
            comparison_x = first_point_x_1
            comparison_y = first_point_y_1

        row[4] = str(min(updated_point_x, comparison_x))
        row[5] = str(max(updated_point_x, comparison_x))
        row[6] = str(min(updated_point_y, comparison_y))
        row[7] = str(max(updated_point_y, comparison_y))

        return " ".join(row), x_2

    def SolveLinearSystem():
        bound_1, bound_2, bound_value_1, bound_value_2, bound_derivative_1, bound_derivative_2 = sympy.symbols(
            "raja_1 raja_2 raja_arvo_1 raja_arvo_2 raja_derivaatta_1 raja_derivaatta_2")

        others = sympy.symbols("a b c d")

        M = sympy.Matrix([
            [bound_1 ** 3, bound_1 ** 2, bound_1, 1, bound_value_1],
            [bound_2 ** 3, bound_2 ** 2, bound_2, 1, bound_value_2],
            [3 * bound_1 ** 2, 2 * bound_1, 1, 0, bound_derivative_1],
            [3 * bound_2 ** 2, 2 * bound_2, 1, 0, bound_derivative_2]
        ])

        solution = sympy.linsolve(M, others)

        solution_tuple = next(iter(solution))

        for variable, value in zip(others, solution_tuple):
            print(f"{variable} = {value}")

RoadNetworkBuilder()