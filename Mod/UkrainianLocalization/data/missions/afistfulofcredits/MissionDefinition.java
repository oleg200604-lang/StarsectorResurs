package data.missions.afistfulofcredits;

import com.fs.starfarer.api.fleet.FleetGoal;
import com.fs.starfarer.api.fleet.FleetMemberType;
import com.fs.starfarer.api.impl.campaign.ids.BattleObjectives;
import com.fs.starfarer.api.impl.campaign.ids.StarTypes;
import com.fs.starfarer.api.mission.FleetSide;
import com.fs.starfarer.api.mission.MissionDefinitionAPI;
import com.fs.starfarer.api.mission.MissionDefinitionPlugin;

public class MissionDefinition implements MissionDefinitionPlugin {

	public void defineMission(MissionDefinitionAPI api) {

		// Set up the fleets so we can add ships and fighter wings to them.
		// In this scenario, the fleets are attacking each other, but
		// in other scenarios, a fleet may be defending or trying to escape
		api.initFleet(FleetSide.PLAYER, "ISS", FleetGoal.ATTACK, false);
		api.initFleet(FleetSide.ENEMY, "ISS", FleetGoal.ATTACK, true);

//		api.getDefaultCommander(FleetSide.PLAYER).getStats().setSkillLevel(Skills.COORDINATED_MANEUVERS, 3);
//		api.getDefaultCommander(FleetSide.PLAYER).getStats().setSkillLevel(Skills.ELECTRONIC_WARFARE, 3);
		
		// Set a small blurb for each fleet that shows up on the mission detail and
		// mission results screens to identify each side.
		api.setFleetTagline(FleetSide.PLAYER, "\u201e\u041f\u0440\u043e\u0441\u0442\u043e \u0447\u0435\u0441\u043d\u0438\u0439 \u0442\u043e\u0440\u0433\u043e\u0432\u0435\u0446\u044c, \u0449\u043e \u043d\u0430\u043c\u0430\u0433\u0430\u0454\u0442\u044c\u0441\u044f \u0437\u0430\u0440\u043e\u0431\u0438\u0442\u0438 \u043d\u0430 \u0436\u0438\u0442\u0442\u044f, \u043e\u0444\u0456\u0446\u0435\u0440\u0435.\u201c");
		api.setFleetTagline(FleetSide.ENEMY, "\u041d\u0435\u0433\u0456\u0434\u043d\u0430, \u043f\u043e\u0434\u0432\u0456\u0439\u043d\u0430 \u0433\u0440\u0430: \u041c\u0443\u043d \u201e\u0412\u0438\u0441\u043e\u043a\u0438\u0439 \u0420\u0430\u0434\u201c \u0421\u0430\u043b\u0430\u0437\u0430\u0440 \u043d\u0430 \u0456\u0440\u0436\u0430\u0432\u043e\u043c\u0443 \u043c\u0443\u043b\u0456");
		
		// These show up as items in the bulleted list under 
		// "Tactical Objectives" on the mission detail screen
		api.addBriefingItem("\u041f\u043e\u043a\u0430\u0436\u0456\u0442\u044c \u041c\u0443\u043d \u201e\u0412\u0438\u0441\u043e\u043a\u0438\u0439 \u0420\u0430\u0434\u201c, \u0449\u043e \u043e\u0437\u043d\u0430\u0447\u0430\u0454 \u043f\u043e\u0440\u0443\u0448\u0438\u0442\u0438 \u0443\u0433\u043e\u0434\u0443");
		api.addBriefingItem("\u041d\u0435 \u0432\u0442\u0440\u0430\u0447\u0430\u0439\u0442\u0435 \u201eStranger II\u201c \u2014 \u0446\u0435 \u043c\u043e\u044f \u043d\u0430\u0439\u0446\u0456\u043d\u043d\u0456\u0448\u0430 \u0432\u043b\u0430\u0441\u043d\u0456\u0441\u0442\u044c");
		api.addBriefingItem("\u0414\u0432\u0438\u0433\u0443\u043d\u0438 \u043a\u043e\u0440\u0430\u0431\u043b\u044f \u041c\u0443\u043d \u043c\u0430\u044e\u0442\u044c \u0434\u0435\u043b\u0456\u043a\u0430\u0442\u043d\u0456 \u043c\u043e\u0434\u0438\u0444\u0456\u043a\u0430\u0446\u0456\u0457; \u0432\u0438\u043a\u043e\u0440\u0438\u0441\u0442\u0430\u0439\u0442\u0435 \u0440\u0430\u043a\u0435\u0442\u0438 \u0420\u0421\u0414 \u201e\u0421\u0430\u043b\u0430\u043c\u0430\u043d\u0434\u0440\u0430\u201c, \u0449\u043e\u0431 \u0437\u0430\u043b\u0438\u0448\u0438\u0442\u0438 \u0457\u0457 \u0434\u0440\u0435\u0439\u0444\u0443\u0432\u0430\u0442\u0438");
		
		boolean testMode = false;
		// Set up the player's fleet.  Variant names come from the
		// files in data/variants and data/variants/fighters
		//api.addToFleet(FleetSide.PLAYER, "station_small_Standard", FleetMemberType.SHIP, "Test Station", false);
		if (!testMode) {
			api.addToFleet(FleetSide.PLAYER, "lasher_Standard", FleetMemberType.SHIP, "Stranger II", true);
			api.addToFleet(FleetSide.PLAYER, "hound_d_Standard", FleetMemberType.SHIP, "Milk Run", false);
			
			// Set up the enemy fleet.
			api.addToFleet(FleetSide.ENEMY, "mule_d_pirates_Smuggler", FleetMemberType.SHIP, "Cherenkov Bloom", false);
			
			api.defeatOnShipLoss("Stranger II");
		}
		
		if (testMode) {
//			FleetMemberAPI member = api.addToFleet(FleetSide.PLAYER, "omen_PD", FleetMemberType.SHIP, "Milk Run", true);
//			member.getCaptain().getStats().setSkillLevel(Skills.IMPACT_MITIGATION, 2);
//			member.getCaptain().getStats().setSkillLevel(Skills.SHIELD_MODULATION, 2);
//			member.getCaptain().getStats().setSkillLevel(Skills.HELMSMANSHIP, 2);
			
			api.addToFleet(FleetSide.PLAYER, "falcon_Attack", FleetMemberType.SHIP, "Stranger II", true);
	//		PersonAPI person = new AICoreOfficerPluginImpl().createPerson(Commodities.ALPHA_CORE, null, null);
	//		member.setCaptain(person);
			
			api.addToFleet(FleetSide.ENEMY, "lasher_CS", FleetMemberType.SHIP, "Cherenkov Bloom", false);
			api.addToFleet(FleetSide.ENEMY, "lasher_CS", FleetMemberType.SHIP, null, false);
			api.addToFleet(FleetSide.ENEMY, "lasher_CS", FleetMemberType.SHIP, null, false);
			
			api.addObjective(0, 4000, BattleObjectives.SENSOR_JAMMER);
			api.addObjective(4000, 0, BattleObjectives.COMM_RELAY);
			api.addObjective(-3000, -2000, BattleObjectives.NAV_BUOY);
		}
		
		// Set up the map.
		float width = 12000f;
		float height = 12000f;
		
		if (testMode) {
			width += 4000;
			height += 8000;
		}
		
		api.initMap((float)-width/2f, (float)width/2f, (float)-height/2f, (float)height/2f);
		
		float minX = -width/2;
		float minY = -height/2;
		
		// Add an asteroid field
		api.addAsteroidField(minX, minY + height / 2, 0, 8000f,
							 20f, 70f, 100);
		
		api.addPlanet(0, 0, 50f, StarTypes.RED_GIANT, 250f, true);
		
	}

}
