package data.missions.ambush;

import java.util.List;

import com.fs.starfarer.api.combat.BaseEveryFrameCombatPlugin;
import com.fs.starfarer.api.combat.CombatEngineAPI;
import com.fs.starfarer.api.fleet.FleetGoal;
import com.fs.starfarer.api.fleet.FleetMemberType;
import com.fs.starfarer.api.mission.FleetSide;
import com.fs.starfarer.api.mission.MissionDefinitionAPI;
import com.fs.starfarer.api.mission.MissionDefinitionPlugin;

public class MissionDefinition implements MissionDefinitionPlugin {

	public void defineMission(MissionDefinitionAPI api) {

		
		// Set up the fleets so we can add ships and fighter wings to them.
		// In this scenario, the fleets are attacking each other, but
		// in other scenarios, a fleet may be defending or trying to escape
		api.initFleet(FleetSide.PLAYER, "TTS", FleetGoal.ATTACK, false, 5);
		api.initFleet(FleetSide.ENEMY, "HSS", FleetGoal.ATTACK, true);

		// Set a small blurb for each fleet that shows up on the mission detail and
		// mission results screens to identify each side.
		api.setFleetTagline(FleetSide.PLAYER, "\u0424\u0430\u0437\u043e\u0432\u0430 \u0433\u0440\u0443\u043f\u0430 \u0422\u0440\u0438-\u0422\u0430\u0447\u0456\u043e\u043d \u201e\u0413\u0430\u043c\u043c\u0430 III\u201c");
		api.setFleetTagline(FleetSide.ENEMY, "\u0421\u043f\u0435\u0446\u0456\u0430\u043b\u044c\u043d\u0456 \u043f\u0440\u043e\u0442\u0438\u0440\u0435\u0439\u0434\u0435\u0440\u0441\u044c\u043a\u0456 \u043f\u0430\u0442\u0440\u0443\u043b\u044c\u043d\u0456 \u0441\u0438\u043b\u0438 \u0413\u0435\u0433\u0435\u043c\u043e\u043d\u0456\u0457");
		
		// These show up as items in the bulleted list under 
		// "Tactical Objectives" on the mission detail screen
		api.addBriefingItem("\u0417\u043d\u0438\u0449\u0442\u0435 \u0432\u0441\u0456 \u0432\u043e\u0440\u043e\u0436\u0456 \u0441\u0438\u043b\u0438");
		api.addBriefingItem("\u0412\u0438\u043a\u043e\u0440\u0438\u0441\u0442\u043e\u0432\u0443\u0439\u0442\u0435 \u0420\u041c\u0414 \u201e\u0421\u0430\u0431\u043e\u201c, \u0449\u043e\u0431 \u043f\u0435\u0440\u0435\u0432\u0430\u043d\u0442\u0430\u0436\u0438\u0442\u0438 \u043c\u0456\u0446\u043d\u0456 \u0446\u0456\u043b\u0456, \u0430 \u043f\u043e\u0442\u0456\u043c \u0434\u043e\u0431\u0438\u0432\u0430\u0439\u0442\u0435 \u0457\u0445 \u0442\u043e\u0440\u043f\u0435\u0434\u0430\u043c\u0438 \u201e\u0416\u043d\u0435\u0446\u044c\u201c");
		api.addBriefingItem("\u041f\u0430\u043c\u2019\u044f\u0442\u0430\u0439\u0442\u0435: \u0432\u0430\u0448\u0430 \u0431\u0440\u043e\u043d\u044f \u043c\u043e\u0436\u0435 \u0431\u0435\u0437\u043f\u0435\u0447\u043d\u043e \u0432\u0438\u0442\u0440\u0438\u043c\u0443\u0432\u0430\u0442\u0438 \u0432\u043b\u0443\u0447\u0430\u043d\u043d\u044f \u043f\u0440\u043e\u0442\u0438\u0432\u0438\u043d\u0438\u0449\u0443\u0432\u0430\u043b\u044c\u043d\u0438\u0445 \u0440\u0430\u043a\u0435\u0442");
		
		// Set up the player's fleet.  Variant names come from the
		// files in data/variants and data/variants/fighters
		//api.addToFleet(FleetSide.PLAYER, "harbinger_Strike", FleetMemberType.SHIP, "TTS Invisible Hand", true, CrewXPLevel.VETERAN);
		api.addToFleet(FleetSide.PLAYER, "doom_Strike", FleetMemberType.SHIP, "TTS Invisible Hand", true);
		api.addToFleet(FleetSide.PLAYER, "afflictor_Strike", FleetMemberType.SHIP, "TTS Antithesis", false);
		api.addToFleet(FleetSide.PLAYER, "shade_Assault", FleetMemberType.SHIP, "TTS Blind Consequence", false);

		api.defeatOnShipLoss("TTS Invisible Hand");
		
		// Set up the enemy fleet.
		//api.addToFleet(FleetSide.ENEMY, "mule_Standard", FleetMemberType.SHIP, false);
		//api.addToFleet(FleetSide.ENEMY, "tarsus_Standard", FleetMemberType.SHIP, false);
		//api.addToFleet(FleetSide.ENEMY, "buffalo2_FS", FleetMemberType.SHIP, false);
		api.addToFleet(FleetSide.ENEMY, "kite_hegemony_Interceptor", FleetMemberType.SHIP, false);
		api.addToFleet(FleetSide.ENEMY, "kite_hegemony_Interceptor", FleetMemberType.SHIP, false);
		
		api.addToFleet(FleetSide.ENEMY, "enforcer_Elite", FleetMemberType.SHIP, "HSS Judicature", true);
		api.addToFleet(FleetSide.ENEMY, "enforcer_Assault", FleetMemberType.SHIP, "HSS Executor", false);
		api.addToFleet(FleetSide.ENEMY, "lasher_CS", FleetMemberType.SHIP, false);
		api.addToFleet(FleetSide.ENEMY, "lasher_CS", FleetMemberType.SHIP, false);
		
		api.addToFleet(FleetSide.ENEMY, "condor_Strike", FleetMemberType.SHIP, false);
		
		// Set up the map.
		float width = 24000f;
		float height = 18000f;
		api.initMap((float)-width/2f, (float)width/2f, (float)-height/2f, (float)height/2f);
		
		float minX = -width/2;
		float minY = -height/2;
		
		api.addNebula(minX + width * 0.5f - 300, minY + height * 0.5f, 1000);
		api.addNebula(minX + width * 0.5f + 300, minY + height * 0.5f, 1000);
		
		for (int i = 0; i < 5; i++) {
			float x = (float) Math.random() * width - width/2;
			float y = (float) Math.random() * height - height/2;
			float radius = 100f + (float) Math.random() * 400f; 
			api.addNebula(x, y, radius);
		}
		
		// Add an asteroid field
		api.addAsteroidField(minX + width/2f, minY + height/2f, 0, 8000f,
								20f, 70f, 100);
		
		api.addPlugin(new BaseEveryFrameCombatPlugin() {
			public void init(CombatEngineAPI engine) {
				engine.getContext().setStandoffRange(6000f);
			}
			public void advance(float amount, List events) {
			}
		});
		
	}

}




