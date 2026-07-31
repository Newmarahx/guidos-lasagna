EXPECTED_BAKE_TIME = 40
  time_elapsed = int(input("How many actual minutes has the lasagna been in the oven? : "))
  number_of_layers = int(input("How many layers do you want to add to the lasagna? : "))

  def bake_time_remaining(time_taken):
    return f"Number of minutes the lasagna still needs to bake: {EXPECTED_BAKE_TIME - time_elapsed}"

  def preparation_time_in_minutes(number_of_layers):
    return f"Time needed to make {number_of_layers} of layers is {number_of_layers * 2} minutes."

  def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the elapsed cooking time.

        Parameters:
                number_of_layers (int): The number of layers in the lasagna.
                        elapsed_bake_time (int): Time the lasagna has been baking in the oven.

                            Returns:
                                    int: The total time elapsed (in minutes) preparing and baking.

                                        This function takes two integers representing the number of lasagna
                                            layers and the time already spent baking the lasagna. It calculates
                                                the total elapsed minutes spent cooking (preparing + baking).

                                                    """
    total_mins_elapsed = number_of_layers * 2 + time_elapsed
    return f"Total minutes spent in kitchen cooking: {total_mins_elapsed}"

  bake_time_remaining = bake_time_remaining(time_elapsed)
  preparation_time_in_minutes = preparation_time_in_minutes(number_of_layers)
  elapsed_time_in_minutes = elapsed_time_in_minutes(number_of_layers, time_elapsed)

  print(bake_time_remaining)
  print(preparation_time_in_minutes)
  print(elapsed_time_in_minutes)
