class DummyModel:
    def eval(self, sample):
        task = sample["task"]

        if task == "obtain_iron_pickaxe":
            return [
                "get_wood",
                "craft_wooden_pickaxe",
                "mine_stone",
                "craft_stone_pickaxe",
                "mine_iron",
                "smelt_iron",
                "craft_iron_pickaxe",
            ]

        if task == "obtain_stone_pickaxe":
            return [
                "get_wood",
                "craft_wooden_pickaxe",
                "mine_stone",
                "craft_stone_pickaxe",
            ]

        if task == "obtain_bed":
            return [
                "get_wood",
                "get_wool",
                "craft_bed",
            ]

        return []
