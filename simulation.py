
import mujoco
import mujoco.viewer

from leg import create_leg

# Координаты ног
legs = [
    ("LF",  0.15,  0.175,  1),
    ("RF",  0.15, -0.175, -1),
    ("LR", -0.15,  0.175,  1),
    ("RR", -0.15, -0.175, -1)
]

# Генерация ног
legs_xml = ""
actuators_xml = ""

for name, x, y, axis in legs:

    legs_xml += create_leg(name, x, y, axis)

    for suffix in ["T", "H", "K"]:
        joint = name + suffix + "_joint"

        actuators_xml += f"""
        <position name="{joint}_motor"
                  joint="{joint}"
                  kp="200"
                  kv="5"
                  forcerange="-34.895 34.895"/>
        """

# Полная модель
xml = f"""
<mujoco model="MELDOG">

    <compiler angle="radian"/>

    <option timestep="0.001"
            gravity="0 0 -9.81"/>

    <worldbody>

        <light pos="0 0 3"/>

        <geom name="floor"
              type="plane"
              size="5 5 0.1"/>

        <body name="trunk_link" pos="0 0 0.4274">

            <freejoint/>

            <geom type="box"
                  size="0.4 0.1 0.05"
                  mass="8"/>

            {legs_xml}

        </body>

    </worldbody>

    <actuator>
        {actuators_xml}
    </actuator>

</mujoco>
"""

# Загрузка модели
model = mujoco.MjModel.from_xml_string(xml)
data = mujoco.MjData(model)

print("MELDOG успешно собран!")
print("Тел:", model.nbody)
print("Суставов:", model.njnt)
print("Моторов:", model.nu)

# Симуляция
with mujoco.viewer.launch_passive(model, data) as viewer:

    while viewer.is_running():

        mujoco.mj_step(model, data)
        viewer.sync()
