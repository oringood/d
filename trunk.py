
def create_trunk():
    return """
    <body name="trunk_link" pos="0 0 0.4274">

        <freejoint name="root"/>

        <inertial pos="0 0 0"
                  mass="8.0"
                  diaginertia="0.033333 0.433333 0.453333"/>

        <geom name="trunk_base"
              type="box"
              size="0.4 0.1 0.05"
              rgba="0.2 0.4 0.7 1"/>

    </body>
    """
