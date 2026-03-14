class Model:
    def eval(self, sample):
        """
        Args:
            sample (dict): A sample with keys biome, nearby_structure, task.

        Returns:
            list[str]: Predicted reasoning path.
        """
        raise NotImplementedError
