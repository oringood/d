
from foot import create_foot


def create_leg(name, x, y, trunk_axis):

    foot = create_foot(name)

    return f"""
    <body name="{name}H_link" pos="{x} {y} 0">

        <!-- Сустав корпуса -->
        <joint name="{name}T_joint"
               type="hinge"
               axis="{trunk_axis} 0 0"
               range="-0.7854 0.7854"/>

        <geom type="capsule"
              fromto="0 0 0 0.174 0.0925 0"
              size="0.05"
              mass="2.276"/>

        <!-- Верхняя часть ноги -->
        <body name="{name}UL_link"
              pos="0.174 0.0925 0">

            <joint name="{name}H_joint"
                   type="hinge"
                   axis="0 -1 0"
                   range="-2.0944 2.0944"/>

            <geom type="capsule"
                  fromto="0 0 0 0 0 -0.25"
                  size="0.05"
                  mass="0.474"/>

            <!-- Нижняя часть ноги -->
            <body name="{name}LL_link"
                  pos="0 0 -0.25">

                <joint name="{name}K_joint"
                       type="hinge"
                       axis="0 -1 0"
                       range="-2.7925 2.7925"/>

                <geom type="capsule"
                      fromto="0 0 0 0 0 -0.25"
                      size="0.04"
                      mass="0.079"/>

                {foot}

            </body>
        </body>
    </body>
    """
