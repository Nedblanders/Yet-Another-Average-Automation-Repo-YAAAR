# SNMP MIB module (CISCO-ENTITY-STATE-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-STATE-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:16:04 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(entStateAlarm,
 entStateEntry,
 entStateStandby) = mibBuilder.importSymbols(
    "ENTITY-STATE-MIB",
    "entStateAlarm",
    "entStateEntry",
    "entStateStandby")

(EntityStandbyStatus,) = mibBuilder.importSymbols(
    "ENTITY-STATE-TC-MIB",
    "EntityStandbyStatus")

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
 iso) = mibBuilder.importSymbols(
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
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoEntityStateExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 747)
)
if mibBuilder.loadTexts:
    ciscoEntityStateExtMIB.setRevisions(
        ("2010-06-16 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoEntityStateExtMIB.setLastUpdated("201006160000Z")
if mibBuilder.loadTexts:
    ciscoEntityStateExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntityStateExtMIB.setContactInfo("Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 408 526 4000 E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntityStateExtMIB.setDescription("This MIB is a Cisco Specific extension of ENTITY-STATE-MIB specified in RFC 4268. This MIB module is to add objects which provide additional information related to entity states. This MIB define notifications which are generated when a entity undergoes a redundancy switchover.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoEntityStateExtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoEntityStateExtMIBNotifs = _CiscoEntityStateExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 0)
)
_CiscoEntityStateExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEntityStateExtMIBObjects = _CiscoEntityStateExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 1)
)
_CeStateExtTable_Object = MibTable
ceStateExtTable = _CeStateExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 1, 1)
)
if mibBuilder.loadTexts:
    ceStateExtTable.setStatus("current")
if mibBuilder.loadTexts:
    ceStateExtTable.setDescription("An extension of the entStateTable, defined in ENTITY-STATE-MIB (rfc 4268) providing additional information and control objects for the entities listed in the table.")
_CeStateExtEntry_Object = MibTableRow
ceStateExtEntry = _CeStateExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ceStateExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceStateExtEntry.setDescription("An ciscoEntStateExtTable entry lists objects for providing any additional information for entities. A row in this table is present for every row in entStateEntry.")
_CeStateExtPrevStandbyState_Type = EntityStandbyStatus
_CeStateExtPrevStandbyState_Object = MibTableColumn
ceStateExtPrevStandbyState = _CeStateExtPrevStandbyState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 1, 1, 1, 1),
    _CeStateExtPrevStandbyState_Type()
)
ceStateExtPrevStandbyState.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ceStateExtPrevStandbyState.setStatus("current")
if mibBuilder.loadTexts:
    ceStateExtPrevStandbyState.setDescription("This object indicates the standby state of this entity prior to transitioning to its present standby state.")


class _CeStateExtSwitchoverNotifEnable_Type(Integer32):
    """Custom type ceStateExtSwitchoverNotifEnable based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("followsGlobal", 1),
          ("disabled", 2))
    )


_CeStateExtSwitchoverNotifEnable_Type.__name__ = "Integer32"
_CeStateExtSwitchoverNotifEnable_Object = MibTableColumn
ceStateExtSwitchoverNotifEnable = _CeStateExtSwitchoverNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 1, 1, 1, 2),
    _CeStateExtSwitchoverNotifEnable_Type()
)
ceStateExtSwitchoverNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceStateExtSwitchoverNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ceStateExtSwitchoverNotifEnable.setDescription("A control object to enable/disable ceStateExtStandbySwitchover notification for each entity. followsGlobal(1): The ceStateExtStandbySwitchover notification for this entity is enabled/disabled based on the value of ceStateExtGlobalSwitchoverNotifEnable object. disabled(2): The ceStateExtStandbySwitchover notification is disbaled for this entity. The truth table below explains how the value of ceStateExtSwitchoverNotifEnable and ceStateExtGlobalSwitchoverNotifEnable controls the the generation of this notification for each entity. F = followsGlobal, D = Disabled, E = Enabled local_flag = ceStateExtOperNotifEnable global_flag = ceStateExtGlobalOperNotifEnable local_flag global_flag outcome_per_entity --------------------------------------------- D E D D D D F E E F D D")


class _CeStateExtStandbyStatusNotifEnable_Type(Integer32):
    """Custom type ceStateExtStandbyStatusNotifEnable based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("followsGlobal", 1),
          ("disabled", 2))
    )


_CeStateExtStandbyStatusNotifEnable_Type.__name__ = "Integer32"
_CeStateExtStandbyStatusNotifEnable_Object = MibTableColumn
ceStateExtStandbyStatusNotifEnable = _CeStateExtStandbyStatusNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 1, 1, 1, 3),
    _CeStateExtStandbyStatusNotifEnable_Type()
)
ceStateExtStandbyStatusNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceStateExtStandbyStatusNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ceStateExtStandbyStatusNotifEnable.setDescription("A control object to enable/disable ceStateExtStandbyStatusChange notification for each entity. followsGlobal(1): The ceStateExtStandbyStatusChange notification for this entity is enabled/disabled based on the value of ceStateExtGlobalStandbyStatusNotifEnable object. disabled(2): The ceStateExtStandbyStatusChange notification is disabled for this entity. The truth table below explains how the value of ceStateExtStandbyStatusNotifEnable and ceStateExtGlobalStandbyStatusNotifEnable controls the generation of this notification for each entity. F = followsGlobal, D = Disabled, E = Enabled local_flag = ceStateExtOperNotifEnable global_flag = ceStateExtGlobalOperNotifEnable local_flag global_flag outcome_per_entity --------------------------------------------- D E D D D D F E E F D D")


class _CeStateExtOperNotifEnable_Type(Integer32):
    """Custom type ceStateExtOperNotifEnable based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("followsGlobal", 1),
          ("disabled", 2))
    )


_CeStateExtOperNotifEnable_Type.__name__ = "Integer32"
_CeStateExtOperNotifEnable_Object = MibTableColumn
ceStateExtOperNotifEnable = _CeStateExtOperNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 1, 1, 1, 4),
    _CeStateExtOperNotifEnable_Type()
)
ceStateExtOperNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceStateExtOperNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ceStateExtOperNotifEnable.setDescription("A control object to enable/disable the entStateOperEnabled and entStateOperDisabled notifications (defined in ENTITY-STATE-MIB module) for this entity. followsGlobal(1): The entStateOperEnabled and entStateOperDisabled notifications for this entity are enabled/disabled based on the value of ceStateExtGlobalOperNotifEnable object. disabled(2): The entStateOperEnabled and entStateOperDisabled notifications are disabled for this entity. The truth table below explains how the value of ceStateExtOperNotifEnable and ceStateExtGlobalOperNotifEnable controls the generation of this notification for each entity. F = followsGlobal, D = Disabled, E = Enabled local_flag = ceStateExtOperNotifEnable global_flag = ceStateExtGlobalOperNotifEnable local_flag global_flag outcome_per_entity --------------------------------------------- D E D D D D F E E F D D")
_CiscoEntityStateExtNotifControl_ObjectIdentity = ObjectIdentity
ciscoEntityStateExtNotifControl = _CiscoEntityStateExtNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 1, 2)
)


class _CeStateExtGlobalSwitchoverNotifEnable_Type(Integer32):
    """Custom type ceStateExtGlobalSwitchoverNotifEnable based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CeStateExtGlobalSwitchoverNotifEnable_Type.__name__ = "Integer32"
_CeStateExtGlobalSwitchoverNotifEnable_Object = MibScalar
ceStateExtGlobalSwitchoverNotifEnable = _CeStateExtGlobalSwitchoverNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 1, 2, 1),
    _CeStateExtGlobalSwitchoverNotifEnable_Type()
)
ceStateExtGlobalSwitchoverNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceStateExtGlobalSwitchoverNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ceStateExtGlobalSwitchoverNotifEnable.setDescription("A control object to enable/disable ceStateExtStandbySwitchover notification at the system level. This object should hold any of the below values. enabled(1) - The notif is enabled globally for the system disabled(2)- The notif is disabled globally for the system If the value of this object is 'disabled', then the ceStateExtStandbySwitchover notification will not be generated from the system. If the value of this object is 'enabled', then the generation of this notification for an entity will depend on the value of ceStateExtSwitchoverNotifEnable object for that entity.")


class _CeStateExtGlobalStandbyStatusNotifEnable_Type(Integer32):
    """Custom type ceStateExtGlobalStandbyStatusNotifEnable based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CeStateExtGlobalStandbyStatusNotifEnable_Type.__name__ = "Integer32"
_CeStateExtGlobalStandbyStatusNotifEnable_Object = MibScalar
ceStateExtGlobalStandbyStatusNotifEnable = _CeStateExtGlobalStandbyStatusNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 1, 2, 2),
    _CeStateExtGlobalStandbyStatusNotifEnable_Type()
)
ceStateExtGlobalStandbyStatusNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceStateExtGlobalStandbyStatusNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ceStateExtGlobalStandbyStatusNotifEnable.setDescription("A control object to enable/disable ceStateExtStandbyStatusChange notification at the system level. This object should hold any of the below values. enabled(1) - The notif is enabled globally for the system disabled(2)- The notif is disabled globally for the system If the value of this object is 'disabled', then the ceStateExtStandbyStatusChange notification will not be generated from the system. If the value of this object is 'enabled', then the generation of this notification for an entity will depend on the value of ceStateExtStandbyStatusNotifEnable object for that entity.")


class _CeStateExtGlobalOperNotifEnable_Type(Integer32):
    """Custom type ceStateExtGlobalOperNotifEnable based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CeStateExtGlobalOperNotifEnable_Type.__name__ = "Integer32"
_CeStateExtGlobalOperNotifEnable_Object = MibScalar
ceStateExtGlobalOperNotifEnable = _CeStateExtGlobalOperNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 1, 2, 3),
    _CeStateExtGlobalOperNotifEnable_Type()
)
ceStateExtGlobalOperNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceStateExtGlobalOperNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ceStateExtGlobalOperNotifEnable.setDescription("A control object to enable/disable entStateOperEnabled and entStateOperDisabled notifications at the system level. This object should hold any of the below values. enabled(1) - The notif is enabled globally for the system disabled(2)- The notif is disabled globally for the system If the value of this object is 'disabled', then the ceStateOperEnabled and ceStateOperDisabled notifications will not be generated from the system. If the value of this object is 'enabled', then the generation of this notification for an entity will depend on the value of ceStateExtOperNotifEnable object for that entity.")
_CiscoEntityStateExtMIBConform_ObjectIdentity = ObjectIdentity
ciscoEntityStateExtMIBConform = _CiscoEntityStateExtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 2)
)
_CiscoEntStateExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoEntStateExtMIBCompliances = _CiscoEntStateExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 2, 1)
)
_CiscoEntStateExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoEntStateExtMIBGroups = _CiscoEntStateExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 2, 2)
)
entStateEntry.registerAugmentions(
    ("CISCO-ENTITY-STATE-EXT-MIB",
     "ceStateExtEntry")
)
ceStateExtEntry.setIndexNames(*entStateEntry.getIndexNames())

# Managed Objects groups

ciscoEntStateExtNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 2, 2, 1)
)
ciscoEntStateExtNotifObjectsGroup.setObjects(
    ("CISCO-ENTITY-STATE-EXT-MIB", "ceStateExtPrevStandbyState")
)
if mibBuilder.loadTexts:
    ciscoEntStateExtNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntStateExtNotifObjectsGroup.setDescription("The collection of objects for this MIB module.")

ciscoEntStateExtNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 2, 2, 2)
)
ciscoEntStateExtNotifControlGroup.setObjects(
      *(("CISCO-ENTITY-STATE-EXT-MIB", "ceStateExtSwitchoverNotifEnable"),
        ("CISCO-ENTITY-STATE-EXT-MIB", "ceStateExtStandbyStatusNotifEnable"),
        ("CISCO-ENTITY-STATE-EXT-MIB", "ceStateExtOperNotifEnable"),
        ("CISCO-ENTITY-STATE-EXT-MIB", "ceStateExtGlobalSwitchoverNotifEnable"),
        ("CISCO-ENTITY-STATE-EXT-MIB", "ceStateExtGlobalStandbyStatusNotifEnable"),
        ("CISCO-ENTITY-STATE-EXT-MIB", "ceStateExtGlobalOperNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoEntStateExtNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntStateExtNotifControlGroup.setDescription("The collection of notification control objects for this MIB module.")


# Notification objects

ceStateExtStandbySwitchover = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 0, 1)
)
ceStateExtStandbySwitchover.setObjects(
      *(("ENTITY-STATE-MIB", "entStateAlarm"),
        ("ENTITY-STATE-MIB", "entStateStandby"))
)
if mibBuilder.loadTexts:
    ceStateExtStandbySwitchover.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceStateExtStandbySwitchover.setDescription("This notification is generated after a switchover indicating the change of the entStandbyState to providingService from standbyHot/standbyCold for the entity which took over as active.")

ceStateExtStandbyStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 0, 2)
)
ceStateExtStandbyStatusChange.setObjects(
      *(("ENTITY-STATE-MIB", "entStateAlarm"),
        ("ENTITY-STATE-MIB", "entStateStandby"),
        ("CISCO-ENTITY-STATE-EXT-MIB", "ceStateExtPrevStandbyState"))
)
if mibBuilder.loadTexts:
    ceStateExtStandbyStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceStateExtStandbyStatusChange.setDescription("This notification is generated to indicate a change in an entity's standby status. The previous standby state is indicated by the included value of ceStateExtPrevStandbyState.")


# Notifications groups

ciscoEntStateExtSwitchoverNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 2, 2, 3)
)
ciscoEntStateExtSwitchoverNotifGroup.setObjects(
    ("CISCO-ENTITY-STATE-EXT-MIB", "ceStateExtStandbySwitchover")
)
if mibBuilder.loadTexts:
    ciscoEntStateExtSwitchoverNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEntStateExtSwitchoverNotifGroup.setDescription("The collection of notification generated by this MIB module reporting a switchover.")

ciscoEntStateExtStatusNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 2, 2, 4)
)
ciscoEntStateExtStatusNotifGroup.setObjects(
    ("CISCO-ENTITY-STATE-EXT-MIB", "ceStateExtStandbyStatusChange")
)
if mibBuilder.loadTexts:
    ciscoEntStateExtStatusNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEntStateExtStatusNotifGroup.setDescription("The collection of notification generated by this MIB module reporting the standby state transitions for entities.")


# Agent capabilities


# Module compliance

ciscoEntStateExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 747, 2, 1, 1)
)
ciscoEntStateExtMIBCompliance.setObjects(
      *(("CISCO-ENTITY-STATE-EXT-MIB", "ciscoEntStateExtNotifObjectsGroup"),
        ("CISCO-ENTITY-STATE-EXT-MIB", "ciscoEntStateExtNotifControlGroup"),
        ("CISCO-ENTITY-STATE-EXT-MIB", "ciscoEntStateExtSwitchoverNotifGroup"),
        ("CISCO-ENTITY-STATE-EXT-MIB", "ciscoEntStateExtStatusNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntStateExtMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEntStateExtMIBCompliance.setDescription("The compliance statement for implementations of the CISCO-ENTITY-STATE-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-STATE-EXT-MIB",
    **{"ciscoEntityStateExtMIB": ciscoEntityStateExtMIB,
       "ciscoEntityStateExtMIBNotifs": ciscoEntityStateExtMIBNotifs,
       "ceStateExtStandbySwitchover": ceStateExtStandbySwitchover,
       "ceStateExtStandbyStatusChange": ceStateExtStandbyStatusChange,
       "ciscoEntityStateExtMIBObjects": ciscoEntityStateExtMIBObjects,
       "ceStateExtTable": ceStateExtTable,
       "ceStateExtEntry": ceStateExtEntry,
       "ceStateExtPrevStandbyState": ceStateExtPrevStandbyState,
       "ceStateExtSwitchoverNotifEnable": ceStateExtSwitchoverNotifEnable,
       "ceStateExtStandbyStatusNotifEnable": ceStateExtStandbyStatusNotifEnable,
       "ceStateExtOperNotifEnable": ceStateExtOperNotifEnable,
       "ciscoEntityStateExtNotifControl": ciscoEntityStateExtNotifControl,
       "ceStateExtGlobalSwitchoverNotifEnable": ceStateExtGlobalSwitchoverNotifEnable,
       "ceStateExtGlobalStandbyStatusNotifEnable": ceStateExtGlobalStandbyStatusNotifEnable,
       "ceStateExtGlobalOperNotifEnable": ceStateExtGlobalOperNotifEnable,
       "ciscoEntityStateExtMIBConform": ciscoEntityStateExtMIBConform,
       "ciscoEntStateExtMIBCompliances": ciscoEntStateExtMIBCompliances,
       "ciscoEntStateExtMIBCompliance": ciscoEntStateExtMIBCompliance,
       "ciscoEntStateExtMIBGroups": ciscoEntStateExtMIBGroups,
       "ciscoEntStateExtNotifObjectsGroup": ciscoEntStateExtNotifObjectsGroup,
       "ciscoEntStateExtNotifControlGroup": ciscoEntStateExtNotifControlGroup,
       "ciscoEntStateExtSwitchoverNotifGroup": ciscoEntStateExtSwitchoverNotifGroup,
       "ciscoEntStateExtStatusNotifGroup": ciscoEntStateExtStatusNotifGroup}
)
