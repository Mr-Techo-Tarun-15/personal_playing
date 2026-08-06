import importlib
import unittest


class VisualModulesTest(unittest.TestCase):
    def test_visual_modules_exist_and_return_art(self):
        module_names = [
            "visuals.am_s_u_d_image",
            "visuals.c_s_d_image",
            "visuals.e_p_d_image",
            "visuals.l_m_d_image",
            "visuals.n_s_d_image",
            "visuals.p_s_d_image",
            "visuals.t_s_d_image",
            "visuals.w_s_i_d_image",
        ]

        for module_name in module_names:
            module = importlib.import_module(module_name)
            art = module.get_image()
            self.assertTrue(art)
            self.assertIsInstance(art, str)


if __name__ == "__main__":
    unittest.main()
