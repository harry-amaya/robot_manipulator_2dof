from robot_manipulator_2dof.configuration import ArmParameters


def test_arm_parameters_store_values():
    arm = ArmParameters(
        link_lengths=(1.0, 0.8),
        link_masses=(1.0, 0.5),
        link_inertias=(0.1, 0.05),
        joint_damping=(0.1, 0.1),
    )

    assert arm.link_lengths == (1.0, 0.8)
    assert arm.link_masses == (1.0, 0.5)
    assert arm.link_inertias == (0.1, 0.05)
    assert arm.joint_damping == (0.1, 0.1)
    assert arm.gravity == 9.81