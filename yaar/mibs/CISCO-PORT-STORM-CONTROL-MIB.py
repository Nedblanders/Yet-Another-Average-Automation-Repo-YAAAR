# SNMP MIB module (CISCO-PORT-STORM-CONTROL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PORT-STORM-CONTROL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:57:18 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoPortStormControlMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 362)
)
if mibBuilder.loadTexts:
    ciscoPortStormControlMIB.setRevisions(
        ("2007-10-19 00:00",
         "2003-07-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPortStormControlMIB.setLastUpdated("200710190000Z")
if mibBuilder.loadTexts:
    ciscoPortStormControlMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPortStormControlMIB.setContactInfo("Cisco Systems Customer Services Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoPortStormControlMIB.setDescription("The MIB module for managing Cisco Port Storm Control.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CPortStormControlTrafficType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("broadcast", 1),
          ("multicast", 2),
          ("unicast", 3),
          ("all", 4))
    )

    if mibBuilder.loadTexts:
        description = "The type of traffic that can be configured to be regulated per physical interface."


class CPortStormControlActionType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("filter", 1),
          ("shutdown", 2))
    )

    if mibBuilder.loadTexts:
        description = "The type of storm control action that is configured on a port. An action of filter indicates that packets should be filtered if a storm event is detected on a port. An action of shutdown indicates that the port should be shutdown if a storm event is detected on a port."


class CPortStormControlStatusType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("inactive", 1),
          ("forwarding", 2),
          ("trafficTypeFiltered", 3),
          ("allTrafficFiltered", 4),
          ("shutdown", 5))
    )

    if mibBuilder.loadTexts:
        description = "The current status of storm control on a given interface for a given traffic type. inactive - Indicates that storm control is not enabled for the given traffic type. forwarding - Indicates that storm control is monitoring the traffic type, but no storm event has been detected. trafficTypeFiltered - Indicates that a storm event has has occurred and the particular traffic type is being filtered allTrafficFiltered - Indicates that a storm event has occurred and all traffic received on the interface is being filtered shutdown - Indicates that the interface has been shutdown in response to a storm event."


# MIB Managed Objects in the order of their OIDs

_CiscoPortStormControlMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoPortStormControlMIBNotifs = _CiscoPortStormControlMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 0)
)
_CpscNotificationsPrefix_ObjectIdentity = ObjectIdentity
cpscNotificationsPrefix = _CpscNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 0, 1)
)
_CiscoPortStormControlMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPortStormControlMIBObjects = _CiscoPortStormControlMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1)
)
_CpscConfigObjects_ObjectIdentity = ObjectIdentity
cpscConfigObjects = _CpscConfigObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 1)
)
_CpscThresholdTable_Object = MibTable
cpscThresholdTable = _CpscThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cpscThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    cpscThresholdTable.setDescription("A table of storm control threshold configuration entries.")
_CpscThresholdEntry_Object = MibTableRow
cpscThresholdEntry = _CpscThresholdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 1, 1, 1)
)
cpscThresholdEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PORT-STORM-CONTROL-MIB", "cpscTrafficType"),
)
if mibBuilder.loadTexts:
    cpscThresholdEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpscThresholdEntry.setDescription("A collection of storm control threshold configuration entries. Storm control can be configured for multiple traffic types on a given interface. One entry is created for each interface and the traffic type that can be monitored by the device.")
_CpscTrafficType_Type = CPortStormControlTrafficType
_CpscTrafficType_Object = MibTableColumn
cpscTrafficType = _CpscTrafficType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 1, 1, 1, 1),
    _CpscTrafficType_Type()
)
cpscTrafficType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpscTrafficType.setStatus("current")
if mibBuilder.loadTexts:
    cpscTrafficType.setDescription("This object identifies a particular traffic type for which a management station desires to configure storm control on the given interface (which is identified by its ifIndex).")


class _CpscUpperThreshold_Type(Integer32):
    """Custom type cpscUpperThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_CpscUpperThreshold_Type.__name__ = "Integer32"
_CpscUpperThreshold_Object = MibTableColumn
cpscUpperThreshold = _CpscUpperThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 1, 1, 1, 2),
    _CpscUpperThreshold_Type()
)
cpscUpperThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpscUpperThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cpscUpperThreshold.setUnits("0.01 Percentage")
if mibBuilder.loadTexts:
    cpscUpperThreshold.setDescription("This object represents the upper threshold of total amount of a particular traffic type that can be seen on a given interface, after which a storm event is declared and storm control action is taken. The value represents the traffic as a percentage of total bandwidth of the interface, in units of 0.01 %. For example, if a management station sets the value of cpscUpperThreshold.3.1 as 4000, it means the following: a) storm control is enabled on the interface with ifIndex = 3 for broadcast (1) packets b) if the broadcast traffic received per second on the interface is more than (4000*0.01 = 40%) of the total interface bandwidth, then the system will take storm control actions, as indicated by cpscAction.3 . It should be noted that setting the upper threshold value to anything other than 100% results in storm control being automatically enabled on the given interface, for the given traffic type. An implementation may not be able to support different threshold values for different traffic types, in which case changing the value for one traffic type will automatically result in the threshold value for other types also modified. The default value of this object is implementation- dependent.")


class _CpscLowerThreshold_Type(Integer32):
    """Custom type cpscLowerThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_CpscLowerThreshold_Type.__name__ = "Integer32"
_CpscLowerThreshold_Object = MibTableColumn
cpscLowerThreshold = _CpscLowerThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 1, 1, 1, 3),
    _CpscLowerThreshold_Type()
)
cpscLowerThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpscLowerThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cpscLowerThreshold.setUnits("0.01 Percentage")
if mibBuilder.loadTexts:
    cpscLowerThreshold.setDescription("This object represents the lower threshold of total amount of a particular traffic type. When a filter action (see cpscAction) is in effect on an interface because of a previous storm event, the value of this object determines when the system will stop the filter action. The value represents traffic as percent of total bandwidth of the interface, in units of 0.01 %. For example, if a broadcast(1) storm occurred on an interface with ifIndex 3, and the value of cpscLowerThreshold.3.1 is 2500 (25%), then the system will stop filtering broadcast traffic on that interface if it drops below 25% of the total bandwidth. This value will be ignored if a shutdown action is configured. The value of this object must be equal to or less than the value of the upper threshold specified by cpscUpperThreshold for the same entry. The default value of this object is implementation- dependent. On platforms that only support one threshold level for this traffic type and interface,this object is read-only and always has the same value of the corresponding cpscUpperThreshold for the same entry.")
_CpscActionTable_Object = MibTable
cpscActionTable = _CpscActionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cpscActionTable.setStatus("current")
if mibBuilder.loadTexts:
    cpscActionTable.setDescription("A table of storm control action entries.")
_CpscActionEntry_Object = MibTableRow
cpscActionEntry = _CpscActionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 1, 2, 1)
)
cpscActionEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cpscActionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpscActionEntry.setDescription("An entry containing the storm control action configuration information. An entry is created for each interface that can support the storm control feature.")
_CpscAction_Type = CPortStormControlActionType
_CpscAction_Object = MibTableColumn
cpscAction = _CpscAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 1, 2, 1, 1),
    _CpscAction_Type()
)
cpscAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpscAction.setStatus("current")
if mibBuilder.loadTexts:
    cpscAction.setDescription("This object represents the storm control action taken when the traffic of a particular type exceeds the configured upper threshold values.")


class _CpscNotificationControl_Type(Integer32):
    """Custom type cpscNotificationControl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("stormOccurred", 2),
          ("stormCleared", 3),
          ("both", 4))
    )


_CpscNotificationControl_Type.__name__ = "Integer32"
_CpscNotificationControl_Object = MibTableColumn
cpscNotificationControl = _CpscNotificationControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 1, 2, 1, 2),
    _CpscNotificationControl_Type()
)
cpscNotificationControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpscNotificationControl.setStatus("current")
if mibBuilder.loadTexts:
    cpscNotificationControl.setDescription("This object controls when a storm control notification will be generated. If the object is set to none(1), no notifications will be generated. A notification will be generated when a storm event is detected or cleared when the object is set to stormOccurred(2) or stormCleared(3) respectively. If the object is set to both(4), a notification will be generated both when a storm event is detected and cleared. NOTE: a) The default value of this object is none(1). b) Irrespective of the value of this object, the value of the global object cpscNotificationThreshold controls whether or not a notification will be generated at a given point.")


class _CpscNotificationThreshold_Type(Integer32):
    """Custom type cpscNotificationThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_CpscNotificationThreshold_Type.__name__ = "Integer32"
_CpscNotificationThreshold_Object = MibScalar
cpscNotificationThreshold = _CpscNotificationThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 1, 3),
    _CpscNotificationThreshold_Type()
)
cpscNotificationThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpscNotificationThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cpscNotificationThreshold.setUnits("Notifications per Minute")
if mibBuilder.loadTexts:
    cpscNotificationThreshold.setDescription("The value of object controls the global rate of storm control notifications generated by an entity per minute. A value of 0 indicates no limit, and the entity will generate notifications for each storm event as governed by the cpscNotificationControl for a given interface.")
_CpscStatusObjects_ObjectIdentity = ObjectIdentity
cpscStatusObjects = _CpscStatusObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 2)
)
_CpscStatusTable_Object = MibTable
cpscStatusTable = _CpscStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cpscStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cpscStatusTable.setDescription("A table of storm control status entries.")
_CpscStatusEntry_Object = MibTableRow
cpscStatusEntry = _CpscStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 2, 1, 1)
)
cpscStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PORT-STORM-CONTROL-MIB", "cpscTrafficType"),
)
if mibBuilder.loadTexts:
    cpscStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpscStatusEntry.setDescription("A collection of storm control status entries, one per interface and traffic type. An entry is created for each storm control capable interface and the traffic type with the storm control status information.")
_CpscStatus_Type = CPortStormControlStatusType
_CpscStatus_Object = MibTableColumn
cpscStatus = _CpscStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 2, 1, 1, 1),
    _CpscStatus_Type()
)
cpscStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpscStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpscStatus.setDescription("This object identifies the status of storm control on the interface (identified by ifIndex) corresponding to a particular traffic type (identified by cpscTrafficType). A value of inactive indicates that no storm control has been enabled on the interface for the traffic type.")


class _CpscCurrentLevel_Type(Integer32):
    """Custom type cpscCurrentLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_CpscCurrentLevel_Type.__name__ = "Integer32"
_CpscCurrentLevel_Object = MibTableColumn
cpscCurrentLevel = _CpscCurrentLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 2, 1, 1, 2),
    _CpscCurrentLevel_Type()
)
cpscCurrentLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpscCurrentLevel.setStatus("current")
if mibBuilder.loadTexts:
    cpscCurrentLevel.setUnits("0.01 Percentage")
if mibBuilder.loadTexts:
    cpscCurrentLevel.setDescription("This object identifies the current level of traffic of a particular type on a given interface, as a percentage of the total interface bandwidth. When storm control is inactive, the value is 10000, indicating the maximum level (100% of the particular traffic type is allowed to be received).")
_CpscSuppressedPacket_Type = Counter64
_CpscSuppressedPacket_Object = MibTableColumn
cpscSuppressedPacket = _CpscSuppressedPacket_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 2, 1, 1, 3),
    _CpscSuppressedPacket_Type()
)
cpscSuppressedPacket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpscSuppressedPacket.setStatus("current")
if mibBuilder.loadTexts:
    cpscSuppressedPacket.setDescription("This object represents the total number of packets of a particular traffic type that have been suppressed on a given interface by storm control filter action.")
_CpscHistoryTable_Object = MibTable
cpscHistoryTable = _CpscHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cpscHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cpscHistoryTable.setDescription("A conceptual table to represent the history of storm events on an interface. Management station can use this to get information about the timeline of storm events as to when each event occurred, and when it ended.")
_CpscHistoryEntry_Object = MibTableRow
cpscHistoryEntry = _CpscHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 2, 2, 1)
)
cpscHistoryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PORT-STORM-CONTROL-MIB", "cpscHistoryTrafficType"),
    (0, "CISCO-PORT-STORM-CONTROL-MIB", "cpscHistoryIndex"),
)
if mibBuilder.loadTexts:
    cpscHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpscHistoryEntry.setDescription("A collection of storm control history entries per interface and per traffic type. The number of such entries available is implementation-dependent.")
_CpscHistoryTrafficType_Type = CPortStormControlTrafficType
_CpscHistoryTrafficType_Object = MibTableColumn
cpscHistoryTrafficType = _CpscHistoryTrafficType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 2, 2, 1, 1),
    _CpscHistoryTrafficType_Type()
)
cpscHistoryTrafficType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpscHistoryTrafficType.setStatus("current")
if mibBuilder.loadTexts:
    cpscHistoryTrafficType.setDescription("The traffic type corresponding to this storm history entry.")


class _CpscHistoryIndex_Type(Integer32):
    """Custom type cpscHistoryIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CpscHistoryIndex_Type.__name__ = "Integer32"
_CpscHistoryIndex_Object = MibTableColumn
cpscHistoryIndex = _CpscHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 2, 2, 1, 2),
    _CpscHistoryIndex_Type()
)
cpscHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpscHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpscHistoryIndex.setDescription("A number that uniquely identifies one storm control history entry for a given interface. The index starts at 1 and increases by 1. Although this MIB specification stipulates a maximum of 1K entries, the actual maximum number of history entries returned per interface is implementation-dependent. When the value of this index reaches the actual maximum number of entries supported by an implementation, it will wrap around to 1.")
_CpscHistoryStartTime_Type = TimeStamp
_CpscHistoryStartTime_Object = MibTableColumn
cpscHistoryStartTime = _CpscHistoryStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 2, 2, 1, 3),
    _CpscHistoryStartTime_Type()
)
cpscHistoryStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpscHistoryStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cpscHistoryStartTime.setDescription("The value of sysUpTime when the storm event was declared on the interface for the particular traffic type, and storm control measures were taken.")
_CpscHistoryEndTime_Type = TimeStamp
_CpscHistoryEndTime_Object = MibTableColumn
cpscHistoryEndTime = _CpscHistoryEndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 1, 2, 2, 1, 4),
    _CpscHistoryEndTime_Type()
)
cpscHistoryEndTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpscHistoryEndTime.setStatus("current")
if mibBuilder.loadTexts:
    cpscHistoryEndTime.setDescription("The value of sysUpTime when the storm ceased to exist and the interface was set to its previous normal state. If the interface was shutdown due to user configuration, then the value will be equal to the value of sysUpTime when the interface was shutdown. If the storm event continues to persist when this object is queried, the value returned will be 0.")
_CiscoPortStormControlMIBConform_ObjectIdentity = ObjectIdentity
ciscoPortStormControlMIBConform = _CiscoPortStormControlMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 2)
)
_CiscoPortStormControlMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoPortStormControlMIBCompliances = _CiscoPortStormControlMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 2, 1)
)
_CiscoPortStormControlMIBGroups_ObjectIdentity = ObjectIdentity
ciscoPortStormControlMIBGroups = _CiscoPortStormControlMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 2, 2)
)

# Managed Objects groups

cpscConfigurationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 2, 2, 1)
)
cpscConfigurationGroup.setObjects(
      *(("CISCO-PORT-STORM-CONTROL-MIB", "cpscUpperThreshold"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscLowerThreshold"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscAction"))
)
if mibBuilder.loadTexts:
    cpscConfigurationGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpscConfigurationGroup.setDescription("A collection of objects to configure the Port Storm Control feature on a given interface.")

cpscStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 2, 2, 2)
)
cpscStatusGroup.setObjects(
      *(("CISCO-PORT-STORM-CONTROL-MIB", "cpscStatus"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscCurrentLevel"))
)
if mibBuilder.loadTexts:
    cpscStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpscStatusGroup.setDescription("A collection of objects to provide storm control status on a given interface.")

cpscNotifConfigurationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 2, 2, 4)
)
cpscNotifConfigurationGroup.setObjects(
      *(("CISCO-PORT-STORM-CONTROL-MIB", "cpscNotificationControl"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscNotificationThreshold"))
)
if mibBuilder.loadTexts:
    cpscNotifConfigurationGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpscNotifConfigurationGroup.setDescription("A collection of objects to configure notification information.")

cpscStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 2, 2, 5)
)
cpscStatisticsGroup.setObjects(
    ("CISCO-PORT-STORM-CONTROL-MIB", "cpscSuppressedPacket")
)
if mibBuilder.loadTexts:
    cpscStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpscStatisticsGroup.setDescription("A collection of objects to provide storm control statistics information.")

cpscHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 2, 2, 6)
)
cpscHistoryGroup.setObjects(
      *(("CISCO-PORT-STORM-CONTROL-MIB", "cpscHistoryStartTime"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscHistoryEndTime"))
)
if mibBuilder.loadTexts:
    cpscHistoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpscHistoryGroup.setDescription("A collection of objects to provide storm control history information on a given interface.")


# Notification objects

cpscEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 0, 1, 1)
)
cpscEvent.setObjects(
    ("CISCO-PORT-STORM-CONTROL-MIB", "cpscStatus")
)
if mibBuilder.loadTexts:
    cpscEvent.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpscEvent.setDescription("This notification is sent by the implementation when a storm event occurs on an interface with respect to a particular traffic type. cpscEvent is deprecated and replaced by cpscEventRev1.")

cpscEventRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 0, 2)
)
cpscEventRev1.setObjects(
    ("CISCO-PORT-STORM-CONTROL-MIB", "cpscStatus")
)
if mibBuilder.loadTexts:
    cpscEventRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpscEventRev1.setDescription("This notification is sent by the implementation when a storm event occurs on an interface with respect to a particular traffic type. cpscEventRev1 deprecates cpscEvent to make it RFC 2578 compliant. According to section 8.5 of RFC 2578, the next to last sub-identifier in the name of any newly-defined notification must have the value zero.")


# Notifications groups

cpscNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 2, 2, 3)
)
cpscNotificationGroup.setObjects(
    ("CISCO-PORT-STORM-CONTROL-MIB", "cpscEvent")
)
if mibBuilder.loadTexts:
    cpscNotificationGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpscNotificationGroup.setDescription("A collection of notification objects for user with the cisco port storm control mib.")

cpscNotificationGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 2, 2, 7)
)
cpscNotificationGroupRev1.setObjects(
    ("CISCO-PORT-STORM-CONTROL-MIB", "cpscEventRev1")
)
if mibBuilder.loadTexts:
    cpscNotificationGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpscNotificationGroupRev1.setDescription("A collection of notification objects for user with the cisco port storm control mib.")


# Agent capabilities


# Module compliance

ciscoPortStormControlMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 2, 1, 1)
)
ciscoPortStormControlMIBCompliance.setObjects(
      *(("CISCO-PORT-STORM-CONTROL-MIB", "cpscConfigurationGroup"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscNotifConfigurationGroup"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscNotificationGroup"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscStatusGroup"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscStatisticsGroup"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscHistoryGroup"))
)
if mibBuilder.loadTexts:
    ciscoPortStormControlMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoPortStormControlMIBCompliance.setDescription("The compliance statement for the cisco port storm control MIB.")

ciscoPortStormControlMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 362, 2, 1, 2)
)
ciscoPortStormControlMIBComplianceRev1.setObjects(
      *(("CISCO-PORT-STORM-CONTROL-MIB", "cpscConfigurationGroup"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscNotifConfigurationGroup"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscNotificationGroupRev1"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscStatusGroup"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscStatisticsGroup"),
        ("CISCO-PORT-STORM-CONTROL-MIB", "cpscHistoryGroup"))
)
if mibBuilder.loadTexts:
    ciscoPortStormControlMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPortStormControlMIBComplianceRev1.setDescription("Please enter description here")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PORT-STORM-CONTROL-MIB",
    **{"CPortStormControlTrafficType": CPortStormControlTrafficType,
       "CPortStormControlActionType": CPortStormControlActionType,
       "CPortStormControlStatusType": CPortStormControlStatusType,
       "ciscoPortStormControlMIB": ciscoPortStormControlMIB,
       "ciscoPortStormControlMIBNotifs": ciscoPortStormControlMIBNotifs,
       "cpscNotificationsPrefix": cpscNotificationsPrefix,
       "cpscEvent": cpscEvent,
       "cpscEventRev1": cpscEventRev1,
       "ciscoPortStormControlMIBObjects": ciscoPortStormControlMIBObjects,
       "cpscConfigObjects": cpscConfigObjects,
       "cpscThresholdTable": cpscThresholdTable,
       "cpscThresholdEntry": cpscThresholdEntry,
       "cpscTrafficType": cpscTrafficType,
       "cpscUpperThreshold": cpscUpperThreshold,
       "cpscLowerThreshold": cpscLowerThreshold,
       "cpscActionTable": cpscActionTable,
       "cpscActionEntry": cpscActionEntry,
       "cpscAction": cpscAction,
       "cpscNotificationControl": cpscNotificationControl,
       "cpscNotificationThreshold": cpscNotificationThreshold,
       "cpscStatusObjects": cpscStatusObjects,
       "cpscStatusTable": cpscStatusTable,
       "cpscStatusEntry": cpscStatusEntry,
       "cpscStatus": cpscStatus,
       "cpscCurrentLevel": cpscCurrentLevel,
       "cpscSuppressedPacket": cpscSuppressedPacket,
       "cpscHistoryTable": cpscHistoryTable,
       "cpscHistoryEntry": cpscHistoryEntry,
       "cpscHistoryTrafficType": cpscHistoryTrafficType,
       "cpscHistoryIndex": cpscHistoryIndex,
       "cpscHistoryStartTime": cpscHistoryStartTime,
       "cpscHistoryEndTime": cpscHistoryEndTime,
       "ciscoPortStormControlMIBConform": ciscoPortStormControlMIBConform,
       "ciscoPortStormControlMIBCompliances": ciscoPortStormControlMIBCompliances,
       "ciscoPortStormControlMIBCompliance": ciscoPortStormControlMIBCompliance,
       "ciscoPortStormControlMIBComplianceRev1": ciscoPortStormControlMIBComplianceRev1,
       "ciscoPortStormControlMIBGroups": ciscoPortStormControlMIBGroups,
       "cpscConfigurationGroup": cpscConfigurationGroup,
       "cpscStatusGroup": cpscStatusGroup,
       "cpscNotificationGroup": cpscNotificationGroup,
       "cpscNotifConfigurationGroup": cpscNotifConfigurationGroup,
       "cpscStatisticsGroup": cpscStatisticsGroup,
       "cpscHistoryGroup": cpscHistoryGroup,
       "cpscNotificationGroupRev1": cpscNotificationGroupRev1}
)
