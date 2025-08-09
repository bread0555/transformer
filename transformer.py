import sys

# INITIALISING AND FINALISING


def get_keywords(keywords_file: str):
    """
    Collect keywords from a specified file.

    Parameters:
    - keywords_file (str): The path to the file containing keywords.

    Returns:
    - keywords (list): A list of keywords with newline characters removed.
    """
    # Open keywords file
    with open(keywords_file, "r") as f:
        keywords = f.readlines()
    # Strip newline
    for i in range(len(keywords)):
        keywords[i] = keywords[i].strip()
    # Return keywords as list
    return keywords


def read(python_file: str):
    """
    Reads a specified python file.

    Parameters:
    - python_file (str): The path to the python file being read.

    Returns:
    - lines (list): The python file in a list.
    """
    # Open python file
    with open(python_file, "r") as f:
        lines = f.readlines()
    # Return lines as list
    return lines


def remove_newline(lines: list):
    """
    Removes newline characters from a list.

    Parameters:
    - lines (list): The list to be modified.

    Returns:
    - lines (list): The list without newline characters.
    """
    newline = "\n"

    # Strip newline characters
    for i in range(len(lines)):
        lines[i] = lines[i].strip(newline)
    # Return lines as list
    return lines


def replace_tabs(lines: list):
    """
    Changes tab indentation to space indentation.

    Parameters:
    - lines (list): The list to be modified.

    Returns:
    - lines (list): The list with space indentation.
    """
    tab = "\t"
    spaces = "    "

    # Replace tabs with 4 spaces
    for i in range(len(lines)):
        if tab in lines[i]:
            lines[i] = lines[i].replace(tab, spaces)
    # Return lines as list
    return lines


def remove_comments(lines: list):
    """
    Removes newline characters from a list.

    Parameters:
    - lines (list): The list to be modified.

    Returns:
    - lines (list): The list without comments.
    """
    output = []
    in_quotes = False
    quotes = ["'", '"']
    comment = "#"

    # Iterate through the list to remove commented characters
    for line in lines:
        modified_line = ""
        for i in range(len(line)):
            char = line[i]
            if char in quotes:
                in_quotes = not in_quotes
            if char == comment and not in_quotes:
                break
            else:
                modified_line += char
        output.append(modified_line)
    # Returns output as list
    return output


def remove_blanklines(lines: str):
    """
    Removes lines with nothing in them.

    Parameters:
    - lines (list): The list to be modified.

    Returns:
    - lines (list): The list without blank lines.
    """
    output = []
    newline = "\n"

    # Remove blank lines
    for line in lines:
        if line.strip():
            output.append(line)
    # Delete last line
    if output:
        output[-1] = output[-1].strip(newline)
    # Return output as list
    return output


def add_newline(lines: list):
    """
    Adds a newline character at the end of each line.

    Parameters:
    - lines (list): The list to be modified.

    Returns:
    - lines (list): The list with newline characters added.
    """
    newline = "\n"

    # Adds newline character to every line
    for i in range(len(lines)):
        if i != len(lines) - 1:
            lines[i] += newline
    # Returns lines as list
    return lines


def write(lines: list, output_file: str):
    """
    Writes to a specified python file.

    Parameters:
    - lines (list): The list being written to the python file.
    - python_file (str): The path to the python file being written.
    """
    # Writes lines to output_file
    with open(output_file, "w") as f:
        f.writelines(lines)


def initialise(python_file: str):
    """
    Initialises the python file.

    Parameters:
    - python_file (str): The path to the python file being read.

    Returns:
    - lines (list): The python file in a list (with moifications).
    """
    # Initialises the python file
    lines = read(python_file)
    lines = remove_newline(lines)
    lines = replace_tabs(lines)
    lines = remove_comments(lines)
    lines = remove_blanklines(lines)

    # Return lines as list
    return lines


def finalise(lines: list, output_file: str):
    """
    Finalises the python file.

    Parameters:
    - lines (list): The list being written to the python file.
    - python_file (str): The path to the python file being written.
    """
    # Finalises the python file
    lines = add_newline(lines)
    write(lines, output_file)


def check_input_type(expected_type, actual):
    """
    Checks if object type is same as expected type.

    Parameters:
    - expected_type: The object type expected for actual
    - actual: The object being checked.

    Returns:
    - True if object type and expected type are the same.
    - False if obhect type and expected type are not the same.
    """
    # Checks if object type is same as expected type
    if not isinstance(actual, expected_type):
        return False
    else:
        return True


# REMOVE KEYWORDS


def remove_and_or_not(lines: list):
    """
    Removes the "and", "or", "not" keywords and replaces them with
    something logically similar.

    Parameters:
    - lines (list): The list being edited.

    Returns:
    - lines (list): The edited list.
    """
    # Checks if lines is a list
    if not check_input_type(list, lines):
        return lines
    # Initialise variables
    and_kw = "and"
    and_bit = "&"
    or_kw = "or"
    or_bit = "|"
    not_kw = "not"
    not_replacement = "False =="

    # Iterate through lines
    for i in range(len(lines)):
        indents = 0
        # Determine number of spaces before line starts
        for char in lines[i]:
            if char == " ":
                indents += 1
            else:
                break
        # Split lines into temp
        temp = lines[i].split()
        for j in range(len(temp)):
            # If temp[j] is and, replace with bitwise counterpart
            if temp[j] == and_kw:
                temp[j] = and_bit
            # If temp[j] is or, replace with bitwise counterpart
            elif temp[j] == or_kw:
                temp[j] = or_bit
            # If temp[j] and temp[j + 1] is not, replace with nothing
            elif temp[j] == not_kw and temp[j + 1] == not_kw:
                temp[j] = ""
                temp[j + 1] = ""
            # If temp[j] is not, replace with not replacement
            elif temp[j] == not_kw:
                temp[j] = not_replacement
        # Join line back together
        lines[i] = " " * indents + " ".join(temp)
    # Return lines as list
    return lines


def remove_assert(lines: list):
    """
    Removes the "assert" keyword and replaces them with something
    logically similar.

    Parameters:
    - lines (list): The list being edited.

    Returns:
    - lines (list): The edited list.
    """
    # Checks if lines is a list
    if not check_input_type(list, lines):
        return lines
    # Initialises variables
    space = " "
    assert_kw = "assert"
    assert_rplc = "raise AssertionError"

    # Iterate through lines
    i = 0
    while i < len(lines):
        # If the stripped line starts with assert
        if (
            lines[i].strip().startswith(assert_kw + space)
            or lines[i].strip() == assert_kw
        ):
            indents = 0
            # Record the indentation
            for j in range(len(lines[i])):
                if lines[i][j] == space:
                    indents += 1
                else:
                    break
            # Initialise variables to check if comma is in quotes
            single_quotes = "'"
            double_quotes = '"'
            in_single_quotes = False
            in_double_quotes = False

            # Iterates from the back of the string to the front
            for j in range(len(lines[i]) - 1, 0, -1):
                # If single quote found
                # Inverse in single quotes boolean
                if lines[i][j] == single_quotes:
                    in_single_quotes = not in_single_quotes
                # If double quote found
                # Inverse in double quotes boolean
                if lines[i][j] == double_quotes:
                    in_double_quotes = not in_double_quotes
                # If double equals are found
                if lines[i][j] == "=":
                    if lines[i][j - 1] == "=":
                        # put lines[i] in assert_parts as list
                        assert_parts = [lines[i]]
                        break
                # If comma found and not in single or double quotes
                if (
                    lines[i][j] == ","
                    and not in_single_quotes
                    and not in_double_quotes
                ):
                    # Split the line at the comma (excluding)
                    assert_parts = [lines[i][:j], lines[i][j + 1 :]]
                    break
            # Remove the assert keyword and place into condiion
            try:
                condition = assert_parts[0].replace(assert_kw, "").strip()
            except UnboundLocalError:
                condition = ""
            # If there are 2 elements in list
            # Place the second into message
            try:
                message = assert_parts[1].strip()
            # Else, make the message nothing
            except IndexError:
                message = ""
            except UnboundLocalError:
                message = ""
            # Rewrite the assert line
            lines[i] = f"{indents * space}if not ({condition}):"
            # Insert raiseAssertionError
            # If there is no message on next line
            if message == "":
                lines.insert(i + 1, f"{(indents + 4) * space}{assert_rplc}")
            # Insert raiseAssertionError with message on next line
            elif message != "":
                lines.insert(
                    i + 1, f"{(indents + 4) * space}{assert_rplc}({message})"
                )
            # Decreate iterator by one, because 1 line was inserted
            i -= 1
        # Increate iterator by one, to iterate through lines
        i += 1
    # Return lines as list
    return lines


def remove_elif_else(lines: list):
    """
    Removes the "elif", "else" keywords and replaces them with
    something logically similar.

    Parameters:
    - lines (list): The list being edited.

    Returns:
    - lines (list): The edited list.
    """
    # Checks if lines is a list
    if not check_input_type(list, lines):
        return lines
    # Initialises variables
    max_indents = 0
    conditions = []

    space = " "
    if_kw = "if"
    elif_kw = "elif"
    else_kw = "else"

    # Iterates through lines to find ones that start with the keywords
    for line in lines:
        if (
            line.lstrip().startswith(if_kw + space)
            or line.lstrip().startswith(elif_kw + space)
            or line.lstrip().startswith(else_kw + space)
        ):
            indents_line = 0
            # If found, calculate the indentation
            for char in line:
                if char == space:
                    indents_line += 1
                else:
                    break
            # If indentation is more than max indentation, replace it
            if indents_line > max_indents:
                max_indents = indents_line
    # Iterate through each indentation
    for i in range(max_indents + 1):
        # Iterate through each line
        for j in range(len(lines)):
            # If line starts with the specified indentation and "if"
            if lines[j].startswith(f"{space * i}{if_kw}{space}"):
                # Wipe temp and conditions
                temp = []
                conditions = []
                # Remove the colon and "if" statement
                temp = lines[j].replace(":", "").strip().lstrip(if_kw)
                temp = temp.strip()
                # Append temp to conditions
                conditions.append(temp.strip())
            # If line starts with the specified indentation and "elif"
            elif lines[j].startswith(f"{space * i}{elif_kw}"):
                # Wipe temp
                temp = []
                # Remove the colon and "elif" statement
                temp = lines[j].replace(":", "").strip().lstrip(elif_kw)
                temp = temp.strip()
                # Iterate through the conditions list
                # And concate to lines[j]
                for k in range(len(conditions)):
                    if len(conditions) == 1:
                        lines[
                            j
                        ] = f"{space *i}if not ({conditions[0]}) and ({temp}):"
                        break
                    if k == 0:
                        lines[j] = f"{space * i}if not ({conditions[k]}) and "
                    elif k == (len(conditions) - 1):
                        lines[j] += f"not ({conditions[k]}) and ({temp}):"
                    else:
                        lines[j] += f"not ({conditions[k]}) and "
                # Append temp to conditions
                conditions.append(temp.strip())
            # If the line starts with the specified indentation
            # And "else:"
            elif lines[j].startswith(f"{space * i}{else_kw}:"):
                # Replace with the indentation and not
                lines[j] = f"{space * i}{if_kw} not ("
                # Concatinate conditions to lines[j]
                for k in range(len(conditions)):
                    if k == len(conditions) - 1:
                        lines[j] += conditions[k] + ")" + ":"
                    else:
                        lines[j] += conditions[k] + ") and not ("
    # Returns lines as list
    return lines


def remove_for_loop(lines: list, var_name="_counter"):
    """
    Removes the "for" keyword and replaces them with something
    logically similar. (for loop to while loop)

    Parameters:
    - lines (list): The list being edited.

    Returns:
    - lines (list): The edited list.
    """
    # Checks if lines is a list
    if not check_input_type(list, lines):
        return lines
    # Initialise variables
    space = " "
    spaces = "    "
    for_kw = "for"
    in_kw = "in"
    while_kw = "while"

    # Iterate through lines
    i = 0
    while i < len(lines):
        # If there is a for loop and range() in lines[i]
        if (
            lines[i].lstrip().startswith(for_kw + space)
            and "range(" in lines[i]
        ):
            # Calculate indentation of lines[i]
            indents_line = 0
            for j in range(len(lines[i])):
                if lines[i][j] == space:
                    indents_line += 1
                else:
                    break
            # Divide max indents by 4
            max_indents = int(indents_line / 4)

            # Split the for loop then assign
            # Parts of it to different variables
            loop_split = (
                lines[i]
                .replace(for_kw + space, "")
                .split(space + in_kw + space)
            )
            loop_var = loop_split[0].strip()
            range_ls = (
                loop_split[1].replace("range(", "").replace("):", "").strip()
            )
            range_ls = range_ls.replace(space, "").split(",")

            # Assigns elements of range_ls to start, stop, step
            # Depending on number of elements in range_ls
            # Skips if invalid

            if not range_ls:
                continue
            if len(range_ls) == 1:
                start = 0
                stop = range_ls[0]
                step = 1
            elif len(range_ls) == 2:
                start = range_ls[0]
                stop = range_ls[1]
                step = 1
            elif len(range_ls) == 3:
                start = range_ls[0]
                stop = range_ls[1]
                step = range_ls[2]
            # Replace the for loop with a while loop
            lines[i] = f"{spaces * max_indents}{while_kw} {loop_var} < {stop}:"
            # Inserts a line to assign start to the loop variable
            lines.insert(i, f"{spaces * max_indents}{loop_var} = {start}")

            i += 1
            # Iterates through lines after the for loop
            for j in range(i + 1, len(lines)):
                if not lines[j].startswith(f"{spaces * (max_indents + 1)}"):
                    lines.insert(
                        j, f"{spaces * (max_indents + 1)}{loop_var} += {step}"
                    )
                    break
                # Inserts line to increase the variable by step
                # If on last line
                if j == len(lines) - 1:
                    lines.append(
                        f"{spaces * (max_indents + 1)}{loop_var} += {step}"
                    )
                    break
        # If there is a for loop in lines[i]
        elif lines[i].lstrip().startswith(for_kw + space):
            # Calculate indentation of lines[i]
            indents_line = 0
            for j in range(len(lines[i])):
                if lines[i][j] == space:
                    indents_line += 1
                else:
                    break
            # Divide max indents by 4
            max_indents = int(indents_line / 4)

            # Split the for loop then assign
            # Parts of it to different variables
            loop_split = (
                lines[i]
                .replace(for_kw + space, "")
                .split(space + in_kw + space)
            )
            var = loop_split[0].strip()
            iterable = loop_split[1].replace(":", "").strip()

            # Replace the for loop with a while loop
            lines[
                i
            ] = f"{spaces * max_indents}{while_kw} {var}{var_name} < len({iterable}):"
            # Inserts line that assigns a value to a loop variable by
            # Indexing an iterable
            lines.insert(
                i + 1,
                f"{spaces * (max_indents + 1)}{var} = {iterable}[{var}{var_name}]",
            )
            # Initialise variable the start of loop
            # To keep track of iterations
            lines.insert(i, f"{spaces * max_indents}{var}{var_name} = 0")

            i += 1
            # Iterates through lines after the for loop
            for j in range(i + 1, len(lines)):
                # Insert a line to increase the variable by 1
                # If the number of indents is
                # Same as the for loop + 1
                if not lines[j].startswith(f"{spaces * (max_indents + 1)}"):
                    lines.insert(
                        j, f"{spaces * (max_indents + 1)}{var}{var_name} += 1"
                    )
                    break
                # Inserts a line to increase the variable by 1
                # If on last line
                if j == len(lines) - 1:
                    lines.append(
                        (f"{spaces * (max_indents + 1)}{var}{var_name} += 1")
                    )
                    break
        # Increase iterator by 1, to iterate through lines
        i += 1
    # Return lines as list
    return lines


def remove_break(lines: list, unique_var="loop_"):
    """
    Removes the "breal" keyword and replaces them with something
    logically similar.

    Parameters:
    - lines (list): The list being edited.

    Returns:
    - lines (list): The edited list.
    """
    # Checks if lines is a list
    if not check_input_type(list, lines):
        return lines
    # Initialises variables
    space = " "
    for_kw = "for"
    break_kw = "break"
    continue_kw = "continue"
    while_kw = "while"

    # Runs remove for loop if for keyword is found
    for line in lines:
        if line.strip().startswith(for_kw + space):
            lines = remove_for_loop(lines)
    # Iterates through lines
    i = 0
    while i < len(lines):
        # If the line is "break"
        if lines[i].strip() == break_kw:
            # Insert a duplicate
            lines.insert(i + 1, lines[i])
            # Edit the original line to create a unique variable
            lines[i] = lines[i].replace(break_kw, f"{unique_var}{i} = False")
            # Replace "break" with "continue" on the duplicated line
            lines[i + 1] = lines[i + 1].replace(break_kw, continue_kw)

            # Iterate through all lines from "break" found backwards
            for j in range(i, 0, -1):
                # If while loop is found
                if lines[j].strip().startswith(while_kw + space):
                    # Calculate the indentation of lines[j]
                    indents = 0
                    for k in range(len(lines[j])):
                        if lines[j][k] == space:
                            indents += 1
                        else:
                            break
                    # Add a new condition to the while loop
                    lines[j] = lines[j].replace(":", f" and {unique_var}{i}:")
                    # Insert line above to initiate a variable
                    # And set to True
                    lines.insert(j, f"{space * indents}{unique_var}{i} = True")
                    break
            # Decreate iterator by one, because 1 line was inserted
            i -= 2
        # Increate iterator by one, to iterate through lines
        i += 1
    # Return lines as list
    return lines


# EXECUTING THE TRANSFORMER


def main():
    # Gets the keywords from the keywords file
    keywords = get_keywords(sys.argv[2])

    # Initialises the python file
    lines = initialise(sys.argv[1])

    # Check if keyword is in keywords list
    # Runs them if they are in keywords list
    if "break" in keywords:
        lines = remove_break(lines)
    if "for" in keywords:
        lines = remove_for_loop(lines)
    if "else" in keywords or "elif" in keywords:
        lines = remove_elif_else(lines)
    if "assert" in keywords:
        lines = remove_assert(lines)
    if "and" in keywords or "or" in keywords or "not" in keywords:
        lines = remove_and_or_not(lines)
    # Finalise the python file
    finalise(lines, sys.argv[1])


# Runs main() if called
if __name__ == "__main__":
    main()
