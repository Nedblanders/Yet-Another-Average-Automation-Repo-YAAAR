# SNMP MIB module (ENTITY-STATE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ENTITY-STATE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:16:05 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(EntityAdminState,
 EntityAlarmStatus,
 EntityOperState,
 EntityStandbyStatus,
 EntityUsageState) = mibBuilder.importSymbols(
    "ENTITY-STATE-TC-MIB",
    "EntityAdminState",
    "EntityAlarmStatus",
    "EntityOperState",
    "EntityStandbyStatus",
    "EntityUsageState")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso,
 mib_2) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso",
    "mib-2")

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

entityStateMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 131)
)
if mibBuilder.loadTexts:
    entityStateMIB.setRevisions(
        ("2005-11-22 00:00",)
    )
if mibBuilder.loadTexts:
    entityStateMIB.setLastUpdated("200511220000Z")
if mibBuilder.loadTexts:
    entityStateMIB.setOrganization("IETF Entity MIB Working Group")
if mibBuilder.loadTexts:
    entityStateMIB.setContactInfo(" General Discussion: entmib@ietf.org To Subscribe: http://www.ietf.org/mailman/listinfo/entmib http://www.ietf.org/html.charters/entmib-charter.html Sharon Chisholm Nortel Networks PO Box 3511 Station C Ottawa, Ont. K1Y 4H7 Canada schishol@nortel.com David T. Perkins 548 Qualbrook Ct San Jose, CA 95110 USA Phone: 408 394-8702 dperkins@snmpinfo.com ")
if mibBuilder.loadTexts:
    entityStateMIB.setDescription("This MIB defines a state extension to the Entity MIB. Copyright (C) The Internet Society 2005. This version of this MIB module is part of RFC 4268; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_EntStateNotifications_ObjectIdentity = ObjectIdentity
entStateNotifications = _EntStateNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 131, 0)
)
_EntStateObjects_ObjectIdentity = ObjectIdentity
entStateObjects = _EntStateObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 131, 1)
)
_EntStateTable_Object = MibTable
entStateTable = _EntStateTable_Object(
    (1, 3, 6, 1, 2, 1, 131, 1, 1)
)
if mibBuilder.loadTexts:
    entStateTable.setStatus("current")
if mibBuilder.loadTexts:
    entStateTable.setDescription("A table of information about state/status of entities. This is a sparse augment of the entPhysicalTable. Entries appear in this table for values of entPhysicalClass [RFC4133] that in this implementation are able to report any of the state or status stored in this table. ")
_EntStateEntry_Object = MibTableRow
entStateEntry = _EntStateEntry_Object(
    (1, 3, 6, 1, 2, 1, 131, 1, 1, 1)
)
entStateEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    entStateEntry.setStatus("current")
if mibBuilder.loadTexts:
    entStateEntry.setDescription("State information about this physical entity.")
_EntStateLastChanged_Type = DateAndTime
_EntStateLastChanged_Object = MibTableColumn
entStateLastChanged = _EntStateLastChanged_Object(
    (1, 3, 6, 1, 2, 1, 131, 1, 1, 1, 1),
    _EntStateLastChanged_Type()
)
entStateLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entStateLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    entStateLastChanged.setDescription("The value of this object is the date and time when the value of any of entStateAdmin, entStateOper, entStateUsage, entStateAlarm, or entStateStandby changed for this entity. If there has been no change since the last re-initialization of the local system, this object contains the date and time of local system initialization. If there has been no change since the entity was added to the local system, this object contains the date and time of the insertion.")
_EntStateAdmin_Type = EntityAdminState
_EntStateAdmin_Object = MibTableColumn
entStateAdmin = _EntStateAdmin_Object(
    (1, 3, 6, 1, 2, 1, 131, 1, 1, 1, 2),
    _EntStateAdmin_Type()
)
entStateAdmin.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    entStateAdmin.setStatus("current")
if mibBuilder.loadTexts:
    entStateAdmin.setDescription("The administrative state for this entity. This object refers to an entities administrative permission to service both other entities within its containment hierarchy as well other users of its services defined by means outside the scope of this MIB. Setting this object to 'notSupported' will result in an 'inconsistentValue' error. For entities that do not support administrative state, all set operations will result in an 'inconsistentValue' error. Some physical entities exhibit only a subset of the remaining administrative state values. Some entities cannot be locked, and hence this object exhibits only the 'unlocked' state. Other entities cannot be shutdown gracefully, and hence this object does not exhibit the 'shuttingDown' state. A value of 'inconsistentValue' will be returned if attempts are made to set this object to values not supported by its administrative model.")
_EntStateOper_Type = EntityOperState
_EntStateOper_Object = MibTableColumn
entStateOper = _EntStateOper_Object(
    (1, 3, 6, 1, 2, 1, 131, 1, 1, 1, 3),
    _EntStateOper_Type()
)
entStateOper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entStateOper.setStatus("current")
if mibBuilder.loadTexts:
    entStateOper.setDescription("The operational state for this entity. Note that unlike the state model used within the Interfaces MIB [RFC2863], this object does not follow the administrative state. An administrative state of down does not predict an operational state of disabled. A value of 'testing' means that entity currently being tested and cannot therefore report whether it is operational or not. A value of 'disabled' means that an entity is totally inoperable and unable to provide service both to entities within its containment hierarchy, or to other receivers of its service as defined in ways outside the scope of this MIB. A value of 'enabled' means that an entity is fully or partially operable and able to provide service both to entities within its containment hierarchy, or to other receivers of its service as defined in ways outside the scope of this MIB. Note that some implementations may not be able to accurately report entStateOper while the entStateAdmin object has a value other than 'unlocked'. In these cases, this object MUST have a value of 'unknown'.")
_EntStateUsage_Type = EntityUsageState
_EntStateUsage_Object = MibTableColumn
entStateUsage = _EntStateUsage_Object(
    (1, 3, 6, 1, 2, 1, 131, 1, 1, 1, 4),
    _EntStateUsage_Type()
)
entStateUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entStateUsage.setStatus("current")
if mibBuilder.loadTexts:
    entStateUsage.setDescription("The usage state for this entity. This object refers to an entity's ability to service more physical entities in a containment hierarchy. A value of 'idle' means this entity is able to contain other entities but that no other entity is currently contained within this entity. A value of 'active' means that at least one entity is contained within this entity, but that it could handle more. A value of 'busy' means that the entity is unable to handle any additional entities being contained in it. Some entities will exhibit only a subset of the usage state values. Entities that are unable to ever service any entities within a containment hierarchy will always have a usage state of 'busy'. Some entities will only ever be able to support one entity within its containment hierarchy and will therefore only exhibit values of 'idle' and 'busy'.")
_EntStateAlarm_Type = EntityAlarmStatus
_EntStateAlarm_Object = MibTableColumn
entStateAlarm = _EntStateAlarm_Object(
    (1, 3, 6, 1, 2, 1, 131, 1, 1, 1, 5),
    _EntStateAlarm_Type()
)
entStateAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entStateAlarm.setStatus("current")
if mibBuilder.loadTexts:
    entStateAlarm.setDescription("The alarm status for this entity. It does not include the alarms raised on child components within its containment hierarchy. A value of 'unknown' means that this entity is unable to report alarm state. Note that this differs from 'indeterminate', which means that alarm state is supported and there are alarms against this entity, but the severity of some of the alarms is not known. If no bits are set, then this entity supports reporting of alarms, but there are currently no active alarms against this entity.")
_EntStateStandby_Type = EntityStandbyStatus
_EntStateStandby_Object = MibTableColumn
entStateStandby = _EntStateStandby_Object(
    (1, 3, 6, 1, 2, 1, 131, 1, 1, 1, 6),
    _EntStateStandby_Type()
)
entStateStandby.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entStateStandby.setStatus("current")
if mibBuilder.loadTexts:
    entStateStandby.setDescription("The standby status for this entity. Some entities will exhibit only a subset of the remaining standby state values. If this entity cannot operate in a standby role, the value of this object will always be 'providingService'.")
_EntStateConformance_ObjectIdentity = ObjectIdentity
entStateConformance = _EntStateConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 131, 2)
)
_EntStateCompliances_ObjectIdentity = ObjectIdentity
entStateCompliances = _EntStateCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 131, 2, 1)
)
_EntStateGroups_ObjectIdentity = ObjectIdentity
entStateGroups = _EntStateGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 131, 2, 2)
)

# Managed Objects groups

entStateGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 131, 2, 2, 1)
)
entStateGroup.setObjects(
      *(("ENTITY-STATE-MIB", "entStateLastChanged"),
        ("ENTITY-STATE-MIB", "entStateAdmin"),
        ("ENTITY-STATE-MIB", "entStateOper"),
        ("ENTITY-STATE-MIB", "entStateUsage"),
        ("ENTITY-STATE-MIB", "entStateAlarm"),
        ("ENTITY-STATE-MIB", "entStateStandby"))
)
if mibBuilder.loadTexts:
    entStateGroup.setStatus("current")
if mibBuilder.loadTexts:
    entStateGroup.setDescription("Standard Entity State group.")


# Notification objects

entStateOperEnabled = NotificationType(
    (1, 3, 6, 1, 2, 1, 131, 0, 1)
)
entStateOperEnabled.setObjects(
      *(("ENTITY-STATE-MIB", "entStateAdmin"),
        ("ENTITY-STATE-MIB", "entStateAlarm"))
)
if mibBuilder.loadTexts:
    entStateOperEnabled.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    entStateOperEnabled.setDescription("An entStateOperEnabled notification signifies that the SNMP entity, acting in an agent role, has detected that the entStateOper object for one of its entities has transitioned into the 'enabled' state. The entity this notification refers can be identified by extracting the entPhysicalIndex from one of the variable bindings. The entStateAdmin and entStateAlarm varbinds may be examined to find out additional information on the administrative state at the time of the operation state change as well as to find out whether there were any known alarms against the entity at that time that may explain why the physical entity has become operationally disabled.")

entStateOperDisabled = NotificationType(
    (1, 3, 6, 1, 2, 1, 131, 0, 2)
)
entStateOperDisabled.setObjects(
      *(("ENTITY-STATE-MIB", "entStateAdmin"),
        ("ENTITY-STATE-MIB", "entStateAlarm"))
)
if mibBuilder.loadTexts:
    entStateOperDisabled.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    entStateOperDisabled.setDescription("An entStateOperDisabled notification signifies that the SNMP entity, acting in an agent role, has detected that the entStateOper object for one of its entities has transitioned into the 'disabled' state. The entity this notification refers can be identified by extracting the entPhysicalIndex from one of the variable bindings. The entStateAdmin and entStateAlarm varbinds may be examined to find out additional information on the administrative state at the time of the operation state change as well as to find out whether there were any known alarms against the entity at that time that may affect the physical entity's ability to stay operationally enabled.")


# Notifications groups

entStateNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 131, 2, 2, 2)
)
entStateNotificationsGroup.setObjects(
      *(("ENTITY-STATE-MIB", "entStateOperEnabled"),
        ("ENTITY-STATE-MIB", "entStateOperDisabled"))
)
if mibBuilder.loadTexts:
    entStateNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    entStateNotificationsGroup.setDescription("Standard Entity State Notification group.")


# Agent capabilities


# Module compliance

entStateCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 131, 2, 1, 1)
)
entStateCompliance.setObjects(
      *(("ENTITY-STATE-MIB", "entStateGroup"),
        ("ENTITY-STATE-MIB", "entStateNotificationsGroup"))
)
if mibBuilder.loadTexts:
    entStateCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    entStateCompliance.setDescription("The compliance statement for systems supporting the Entity State MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ENTITY-STATE-MIB",
    **{"entityStateMIB": entityStateMIB,
       "entStateNotifications": entStateNotifications,
       "entStateOperEnabled": entStateOperEnabled,
       "entStateOperDisabled": entStateOperDisabled,
       "entStateObjects": entStateObjects,
       "entStateTable": entStateTable,
       "entStateEntry": entStateEntry,
       "entStateLastChanged": entStateLastChanged,
       "entStateAdmin": entStateAdmin,
       "entStateOper": entStateOper,
       "entStateUsage": entStateUsage,
       "entStateAlarm": entStateAlarm,
       "entStateStandby": entStateStandby,
       "entStateConformance": entStateConformance,
       "entStateCompliances": entStateCompliances,
       "entStateCompliance": entStateCompliance,
       "entStateGroups": entStateGroups,
       "entStateGroup": entStateGroup,
       "entStateNotificationsGroup": entStateNotificationsGroup}
)
