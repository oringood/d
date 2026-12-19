
def create_foot(name):
    return f"""
    <body name="{name}_foot_link" pos="0 0 -0.25">

        <geom name="{name}_foot"
              type="sphere"
              pos="0 0 -0.03"
              size="0.035"
              mass="0.037"
              friction="1.2 0.01 0.001"/>

        <site name="{name}_foot_site"
              pos="0 0 -0.03"
              size="0.01"/>

    </body>
    """
