# SNMP MIB module (CISCO-5800-HEALTH-MON-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-5800-HEALTH-MON-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:52 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

cisco5800HealthMonMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 28)
)
if mibBuilder.loadTexts:
    cisco5800HealthMonMIB.setLastUpdated("9708260000Z")
if mibBuilder.loadTexts:
    cisco5800HealthMonMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cisco5800HealthMonMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    cisco5800HealthMonMIB.setDescription("This MIB provides a means to monitor the status of a system's health.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Cisco5800HealthMonObjects_ObjectIdentity = ObjectIdentity
cisco5800HealthMonObjects = _Cisco5800HealthMonObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1)
)
_CiscoHealthMonStatusTable_Object = MibTable
ciscoHealthMonStatusTable = _CiscoHealthMonStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoHealthMonStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonStatusTable.setDescription("The table of status maintained by the health monitor.")
_CiscoHealthMonStatusEntry_Object = MibTableRow
ciscoHealthMonStatusEntry = _CiscoHealthMonStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 1, 1)
)
ciscoHealthMonStatusEntry.setIndexNames(
    (0, "CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonStatusIndex"),
    (0, "CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonStatusType"),
)
if mibBuilder.loadTexts:
    ciscoHealthMonStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonStatusEntry.setDescription("An entry in the status table, containing the information about the status of the health monitoring setup commands. Depending on the configured monitoring type these commands are setup on the shelf or on the system controller. Monitoring iomem is done on the shelf where as monitoring modem and trunk is done on system controller. ciscoHealthMonShelfId, ciscoHealthMonAddress doesn't exist for the modem and trunk monitoring types since they are done on the system controller. ")


class _CiscoHealthMonStatusIndex_Type(Integer32):
    """Custom type ciscoHealthMonStatusIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoHealthMonStatusIndex_Type.__name__ = "Integer32"
_CiscoHealthMonStatusIndex_Object = MibTableColumn
ciscoHealthMonStatusIndex = _CiscoHealthMonStatusIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 1, 1, 1),
    _CiscoHealthMonStatusIndex_Type()
)
ciscoHealthMonStatusIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoHealthMonStatusIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonStatusIndex.setDescription("Unique index for indexing the ciscoHealthMonStatusTable. This index is for SNMP purposes only, and has no intrinsic meaning.")


class _CiscoHealthMonStatusType_Type(Integer32):
    """Custom type ciscoHealthMonStatusType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3),
    )


_CiscoHealthMonStatusType_Type.__name__ = "Integer32"
_CiscoHealthMonStatusType_Object = MibTableColumn
ciscoHealthMonStatusType = _CiscoHealthMonStatusType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 1, 1, 2),
    _CiscoHealthMonStatusType_Type()
)
ciscoHealthMonStatusType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonStatusType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonStatusType.setDescription("Monitoring type modemUtil(1), trunkUtil(2), iomemUtil(3)")
_CiscoHealthMonShelfId_Type = Integer32
_CiscoHealthMonShelfId_Object = MibTableColumn
ciscoHealthMonShelfId = _CiscoHealthMonShelfId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 1, 1, 3),
    _CiscoHealthMonShelfId_Type()
)
ciscoHealthMonShelfId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonShelfId.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonShelfId.setDescription("This is the shelf-id of the monitored shelf.")
_CiscoHealthMonAddress_Type = IpAddress
_CiscoHealthMonAddress_Object = MibTableColumn
ciscoHealthMonAddress = _CiscoHealthMonAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 1, 1, 4),
    _CiscoHealthMonAddress_Type()
)
ciscoHealthMonAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonAddress.setDescription("This is the IP address of the monitored shelf.")


class _CiscoHealthMonDescr_Type(DisplayString):
    """Custom type ciscoHealthMonDescr based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CiscoHealthMonDescr_Type.__name__ = "DisplayString"
_CiscoHealthMonDescr_Object = MibTableColumn
ciscoHealthMonDescr = _CiscoHealthMonDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 1, 1, 5),
    _CiscoHealthMonDescr_Type()
)
ciscoHealthMonDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonDescr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonDescr.setDescription("Textual description of the utilization type being monitored on a shelf. This description is a short textual label, suitable as a human-sensible identification for the rest of the information in the entry.")
_CiscoHealthMonValue_Type = Gauge32
_CiscoHealthMonValue_Object = MibTableColumn
ciscoHealthMonValue = _CiscoHealthMonValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 1, 1, 6),
    _CiscoHealthMonValue_Type()
)
ciscoHealthMonValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonValue.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonValue.setDescription("The current value for the monitoring type on a monitored shelf.")


class _CiscoHealthMonThreshold_Type(Integer32):
    """Custom type ciscoHealthMonThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CiscoHealthMonThreshold_Type.__name__ = "Integer32"
_CiscoHealthMonThreshold_Object = MibTableColumn
ciscoHealthMonThreshold = _CiscoHealthMonThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 1, 1, 7),
    _CiscoHealthMonThreshold_Type()
)
ciscoHealthMonThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonThreshold.setDescription("This is the monitoring threshold value configured through the command line. If the configured monitoring type is io-mem, rmon alarm on the shelf will use this value as the threshold for generating the event. Shelf will be asked to send this generated event trap to the system controller. Once the system controller receives this trap, trap will converted to the health monitor mib format and sent to the management station. If the configured monitoring types are trunk and/or modem, ciscoHealthMonValue is compared with this value and if ciscoHealthMonValue exceeds this value, a notification is sent to the configured management station. Also, a notification will be sent to the management station if the current monitoring value is less than the configured threshold and the previous monitored value is greater than the configured threshold value.")
_CiscoHealthMonThresholdExceedCount_Type = Integer32
_CiscoHealthMonThresholdExceedCount_Object = MibTableColumn
ciscoHealthMonThresholdExceedCount = _CiscoHealthMonThresholdExceedCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 1, 1, 8),
    _CiscoHealthMonThresholdExceedCount_Type()
)
ciscoHealthMonThresholdExceedCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonThresholdExceedCount.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonThresholdExceedCount.setDescription("Number of times monitoring value exceeded the configured threshold value.")
_CiscoHealthMonCountTable_Object = MibTable
ciscoHealthMonCountTable = _CiscoHealthMonCountTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2)
)
if mibBuilder.loadTexts:
    ciscoHealthMonCountTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonCountTable.setDescription("The table of mib entries maintained by the health monitor.")
_CiscoHealthMonCountEntry_Object = MibTableRow
ciscoHealthMonCountEntry = _CiscoHealthMonCountEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1)
)
ciscoHealthMonCountEntry.setIndexNames(
    (0, "CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonCountIndex"),
)
if mibBuilder.loadTexts:
    ciscoHealthMonCountEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonCountEntry.setDescription("An entry in the count table represents the polled data of ceratin mib variables for a router shelf. System controller will do the polling of the mib variables only if system controller can talk to that particular router shelf.")


class _CiscoHealthMonCountIndex_Type(Integer32):
    """Custom type ciscoHealthMonCountIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 9999),
    )


_CiscoHealthMonCountIndex_Type.__name__ = "Integer32"
_CiscoHealthMonCountIndex_Object = MibTableColumn
ciscoHealthMonCountIndex = _CiscoHealthMonCountIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 1),
    _CiscoHealthMonCountIndex_Type()
)
ciscoHealthMonCountIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoHealthMonCountIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonCountIndex.setDescription("Unique index for indexing the ciscoHealthMonCountTable. This unique index represents the shelf-id of the monitored shelf.")
_CiscoHealthMonT1E1LinesUp_Type = Gauge32
_CiscoHealthMonT1E1LinesUp_Object = MibTableColumn
ciscoHealthMonT1E1LinesUp = _CiscoHealthMonT1E1LinesUp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 2),
    _CiscoHealthMonT1E1LinesUp_Type()
)
ciscoHealthMonT1E1LinesUp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonT1E1LinesUp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonT1E1LinesUp.setDescription("The number of active T1 and E1 lines on a shelf. A line is considered as an active line if it is operationally up.")
_CiscoHealthMonT1E1LinesDown_Type = Gauge32
_CiscoHealthMonT1E1LinesDown_Object = MibTableColumn
ciscoHealthMonT1E1LinesDown = _CiscoHealthMonT1E1LinesDown_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 3),
    _CiscoHealthMonT1E1LinesDown_Type()
)
ciscoHealthMonT1E1LinesDown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonT1E1LinesDown.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonT1E1LinesDown.setDescription("The number of inactive T1 and E1 lines on a shelf. This is the special case where a line is counted as down if it is operationally down and administratively up.")
_CiscoHealthMonActiveDS0_Type = Gauge32
_CiscoHealthMonActiveDS0_Object = MibTableColumn
ciscoHealthMonActiveDS0 = _CiscoHealthMonActiveDS0_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 4),
    _CiscoHealthMonActiveDS0_Type()
)
ciscoHealthMonActiveDS0.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonActiveDS0.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonActiveDS0.setDescription("The number of DS0's that are currently in use.")
_CiscoHealthMonTotalDS0_Type = Gauge32
_CiscoHealthMonTotalDS0_Object = MibTableColumn
ciscoHealthMonTotalDS0 = _CiscoHealthMonTotalDS0_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 5),
    _CiscoHealthMonTotalDS0_Type()
)
ciscoHealthMonTotalDS0.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonTotalDS0.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonTotalDS0.setDescription("The total number of DS0's on a shelf. This is based on the number of T1 and E1 lines present on the router shelf. Total DS0 = (# of T1 lines - 1 * 24) + 23 + (# of E1 lines*30).")
_CiscoHealthMonTotalModems_Type = Gauge32
_CiscoHealthMonTotalModems_Object = MibTableColumn
ciscoHealthMonTotalModems = _CiscoHealthMonTotalModems_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 6),
    _CiscoHealthMonTotalModems_Type()
)
ciscoHealthMonTotalModems.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonTotalModems.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonTotalModems.setDescription("The total number of modems installed on a shelf. This is the polled value for cmSystemInstalledModem from the router shelf.")
_CiscoHealthMonModemsInUse_Type = Gauge32
_CiscoHealthMonModemsInUse_Object = MibTableColumn
ciscoHealthMonModemsInUse = _CiscoHealthMonModemsInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 7),
    _CiscoHealthMonModemsInUse_Type()
)
ciscoHealthMonModemsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonModemsInUse.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonModemsInUse.setDescription("The number of modems on a shelf that are in the following states: connected, offHook, loopback, or downloadFirmware. This the polled value for cmSystemModemsInUse from the router shelf.")
_CiscoHealthMonUnavailableModems_Type = Gauge32
_CiscoHealthMonUnavailableModems_Object = MibTableColumn
ciscoHealthMonUnavailableModems = _CiscoHealthMonUnavailableModems_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 8),
    _CiscoHealthMonUnavailableModems_Type()
)
ciscoHealthMonUnavailableModems.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonUnavailableModems.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonUnavailableModems.setDescription("The number of modems on a shelf that cannot accept the calls. They are in the following states: unknown, onHook, busiedOut, disabled, bad, or downloadFirmwareFailed. This is the polled value for cmSystemModemsUnavailable from the router shelf.")
_CiscoHealthMonIOMemUsed_Type = Gauge32
_CiscoHealthMonIOMemUsed_Object = MibTableColumn
ciscoHealthMonIOMemUsed = _CiscoHealthMonIOMemUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 9),
    _CiscoHealthMonIOMemUsed_Type()
)
ciscoHealthMonIOMemUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonIOMemUsed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonIOMemUsed.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoHealthMonIOMemUsed.setDescription("The number of bytes of IO memory that are currently in use by the applications on the shelf. This is the polled value for ciscoMemoryPoolUsed of io-mem type on the router shelf.")
_CiscoHealthMonIOMemFree_Type = Gauge32
_CiscoHealthMonIOMemFree_Object = MibTableColumn
ciscoHealthMonIOMemFree = _CiscoHealthMonIOMemFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 10),
    _CiscoHealthMonIOMemFree_Type()
)
ciscoHealthMonIOMemFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonIOMemFree.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonIOMemFree.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoHealthMonIOMemFree.setDescription("The number of bytes of IO memory that are currently available to use on the shelf.This is the polled value for ciscoMemoryPoolFree of io-mem type on the router shelf.")


class _CiscoHealthMonCPUavgBusy5_Type(Integer32):
    """Custom type ciscoHealthMonCPUavgBusy5 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CiscoHealthMonCPUavgBusy5_Type.__name__ = "Integer32"
_CiscoHealthMonCPUavgBusy5_Object = MibTableColumn
ciscoHealthMonCPUavgBusy5 = _CiscoHealthMonCPUavgBusy5_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 11),
    _CiscoHealthMonCPUavgBusy5_Type()
)
ciscoHealthMonCPUavgBusy5.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonCPUavgBusy5.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonCPUavgBusy5.setDescription("5 minute exponentially-decayed moving average of the CPU busy percentage. This is the polled value for avgBusy5 from the router shelf.")
_CiscoHealthMonUtilEgressInOctet_Type = Counter32
_CiscoHealthMonUtilEgressInOctet_Object = MibTableColumn
ciscoHealthMonUtilEgressInOctet = _CiscoHealthMonUtilEgressInOctet_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 12),
    _CiscoHealthMonUtilEgressInOctet_Type()
)
ciscoHealthMonUtilEgressInOctet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonUtilEgressInOctet.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonUtilEgressInOctet.setDescription("This is the percentage utilization of total number of octets received on all the active egress interface, including framing characters. A port is considered as an egress port if it's ifSpeed > 1544000 % Utilization of ifInOctets = (diff_total_ifInoctets*100)/ (time in seconds * total_speed) .")
_CiscoHealthMonUtilEgressOutOctet_Type = Counter32
_CiscoHealthMonUtilEgressOutOctet_Object = MibTableColumn
ciscoHealthMonUtilEgressOutOctet = _CiscoHealthMonUtilEgressOutOctet_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 13),
    _CiscoHealthMonUtilEgressOutOctet_Type()
)
ciscoHealthMonUtilEgressOutOctet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonUtilEgressOutOctet.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonUtilEgressOutOctet.setDescription("This is the percentage utilization of the total number of octets transmitted out on all the active egress interface, including framing characters. A port is considered as an egress port if it's ifSpeed > 1544000 % Utilization of ifOutOctets = (diff_total_ifOutoctets*100)/ (time in seconds * total_speed) .")


class _CiscoHealthMonShelfLastUpdate_Type(DisplayString):
    """Custom type ciscoHealthMonShelfLastUpdate based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CiscoHealthMonShelfLastUpdate_Type.__name__ = "DisplayString"
_CiscoHealthMonShelfLastUpdate_Object = MibTableColumn
ciscoHealthMonShelfLastUpdate = _CiscoHealthMonShelfLastUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 2, 1, 14),
    _CiscoHealthMonShelfLastUpdate_Type()
)
ciscoHealthMonShelfLastUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonShelfLastUpdate.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonShelfLastUpdate.setDescription("This is the last time at which the system-controller has polled the mib entries from a shelf. However, if system-controller can not talk to that shelf, this entry will have the same time as the last update and a string Lost Contact. All the mib entries corresponding to this shelf will remain as it is until system-controller can talk to this shelf again.")
_CiscoHealthMonNumShelves_Type = Integer32
_CiscoHealthMonNumShelves_Object = MibScalar
ciscoHealthMonNumShelves = _CiscoHealthMonNumShelves_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 3),
    _CiscoHealthMonNumShelves_Type()
)
ciscoHealthMonNumShelves.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonNumShelves.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonNumShelves.setDescription("The total number of shelves monitored by the health monitor.")
_CiscoHealthMonNumT1E1LinesUp_Type = Gauge32
_CiscoHealthMonNumT1E1LinesUp_Object = MibScalar
ciscoHealthMonNumT1E1LinesUp = _CiscoHealthMonNumT1E1LinesUp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 4),
    _CiscoHealthMonNumT1E1LinesUp_Type()
)
ciscoHealthMonNumT1E1LinesUp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonNumT1E1LinesUp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonNumT1E1LinesUp.setDescription("This is the total number of active T1/E1 lines across all the monitored shelves.")
_CiscoHealthMonNumT1E1LinesDown_Type = Gauge32
_CiscoHealthMonNumT1E1LinesDown_Object = MibScalar
ciscoHealthMonNumT1E1LinesDown = _CiscoHealthMonNumT1E1LinesDown_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 5),
    _CiscoHealthMonNumT1E1LinesDown_Type()
)
ciscoHealthMonNumT1E1LinesDown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonNumT1E1LinesDown.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonNumT1E1LinesDown.setDescription("This is the total number of inactive T1/E1 lines across all the monitored shelves.")
_CiscoHealthMonNumActiveDS0_Type = Gauge32
_CiscoHealthMonNumActiveDS0_Object = MibScalar
ciscoHealthMonNumActiveDS0 = _CiscoHealthMonNumActiveDS0_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 6),
    _CiscoHealthMonNumActiveDS0_Type()
)
ciscoHealthMonNumActiveDS0.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonNumActiveDS0.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonNumActiveDS0.setDescription("The total number of DS0's in use across all the monitored shelves.")
_CiscoHealthMonNumTotalDS0_Type = Gauge32
_CiscoHealthMonNumTotalDS0_Object = MibScalar
ciscoHealthMonNumTotalDS0 = _CiscoHealthMonNumTotalDS0_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 7),
    _CiscoHealthMonNumTotalDS0_Type()
)
ciscoHealthMonNumTotalDS0.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonNumTotalDS0.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonNumTotalDS0.setDescription("The total number of DS0's from all the monitored shelves.")
_CiscoHealthMonNumTotalModems_Type = Gauge32
_CiscoHealthMonNumTotalModems_Object = MibScalar
ciscoHealthMonNumTotalModems = _CiscoHealthMonNumTotalModems_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 8),
    _CiscoHealthMonNumTotalModems_Type()
)
ciscoHealthMonNumTotalModems.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonNumTotalModems.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonNumTotalModems.setDescription("This is the total number of ciscoHealthMonTotalModems from all the monitored shelves.")
_CiscoHealthMonNumModemsInUse_Type = Gauge32
_CiscoHealthMonNumModemsInUse_Object = MibScalar
ciscoHealthMonNumModemsInUse = _CiscoHealthMonNumModemsInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 9),
    _CiscoHealthMonNumModemsInUse_Type()
)
ciscoHealthMonNumModemsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonNumModemsInUse.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonNumModemsInUse.setDescription("This is the total number of ciscoHealthMonModemsInUse from all the monitored shelves .")
_CiscoHealthMonNumUnavailableModems_Type = Gauge32
_CiscoHealthMonNumUnavailableModems_Object = MibScalar
ciscoHealthMonNumUnavailableModems = _CiscoHealthMonNumUnavailableModems_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 1, 10),
    _CiscoHealthMonNumUnavailableModems_Type()
)
ciscoHealthMonNumUnavailableModems.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonNumUnavailableModems.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonNumUnavailableModems.setDescription("This is the total number of ciscoHealthMonUnavailableModems from all the monitored shelves.")
_CiscoHealthMonMIBNotificationEnables_ObjectIdentity = ObjectIdentity
ciscoHealthMonMIBNotificationEnables = _CiscoHealthMonMIBNotificationEnables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 2)
)


class _CiscoHealthMonEnableNotification_Type(TruthValue):
    """Custom type ciscoHealthMonEnableNotification based on TruthValue"""
    defaultValue = 2


_CiscoHealthMonEnableNotification_Type.__name__ = "TruthValue"
_CiscoHealthMonEnableNotification_Object = MibScalar
ciscoHealthMonEnableNotification = _CiscoHealthMonEnableNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 2, 1),
    _CiscoHealthMonEnableNotification_Type()
)
ciscoHealthMonEnableNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoHealthMonEnableNotification.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonEnableNotification.setDescription("This variable indicates whether the system produces the ciscoHealthNotification. A false value will prevent notifications from being generated by this system.")
_CiscoHealthMonMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoHealthMonMIBNotificationPrefix = _CiscoHealthMonMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 3)
)
_CiscoHealthMonMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoHealthMonMIBNotifications = _CiscoHealthMonMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 3, 0)
)
_Cisco5800HealthMonMIBConformance_ObjectIdentity = ObjectIdentity
cisco5800HealthMonMIBConformance = _Cisco5800HealthMonMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 4)
)
_Cisco5800HealthMonMIBCompliances_ObjectIdentity = ObjectIdentity
cisco5800HealthMonMIBCompliances = _Cisco5800HealthMonMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 4, 1)
)
_Cisco5800HealthMonMIBGroups_ObjectIdentity = ObjectIdentity
cisco5800HealthMonMIBGroups = _Cisco5800HealthMonMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 4, 2)
)

# Managed Objects groups

cisco5800HealthMonMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 4, 2, 1)
)
cisco5800HealthMonMIBGroup.setObjects(
      *(("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonStatusType"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonShelfId"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonAddress"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonDescr"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonValue"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonThreshold"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonThresholdExceedCount"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonT1E1LinesUp"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonT1E1LinesDown"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonActiveDS0"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonTotalDS0"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonTotalModems"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonModemsInUse"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonUnavailableModems"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonIOMemUsed"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonIOMemFree"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonCPUavgBusy5"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonUtilEgressInOctet"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonUtilEgressOutOctet"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonShelfLastUpdate"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonNumShelves"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonNumT1E1LinesUp"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonNumT1E1LinesDown"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonNumActiveDS0"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonNumTotalDS0"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonNumTotalModems"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonNumModemsInUse"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonNumUnavailableModems"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonEnableNotification"))
)
if mibBuilder.loadTexts:
    cisco5800HealthMonMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisco5800HealthMonMIBGroup.setDescription("A collection of objects providing health monitoring capability to a cisco chassis.")


# Notification objects

ciscoHealthMonNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 3, 0, 1)
)
ciscoHealthMonNotification.setObjects(
      *(("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonStatusType"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonShelfId"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonAddress"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonDescr"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonValue"),
        ("CISCO-5800-HEALTH-MON-MIB", "ciscoHealthMonThreshold"))
)
if mibBuilder.loadTexts:
    ciscoHealthMonNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoHealthMonNotification.setDescription("A ciscoHealthMonNotification is sent if the measured utilization has crossed the threshold value. It will be generated when the value rises above the threshold. ciscoHealthMonShelfId and ciscoHealthMonAddress are optional entries. This entry is valid only if the notification generated for the monitoring types set on the router shelf. This entry will not have anything if notification is generated for the monitoring types set on the system controller.")


# Notifications groups


# Agent capabilities


# Module compliance

cisco5800HealthMonMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 28, 4, 1, 1)
)
cisco5800HealthMonMIBCompliance.setObjects(
    ("CISCO-5800-HEALTH-MON-MIB", "cisco5800HealthMonMIBGroup")
)
if mibBuilder.loadTexts:
    cisco5800HealthMonMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cisco5800HealthMonMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Health Monitor MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-5800-HEALTH-MON-MIB",
    **{"cisco5800HealthMonMIB": cisco5800HealthMonMIB,
       "cisco5800HealthMonObjects": cisco5800HealthMonObjects,
       "ciscoHealthMonStatusTable": ciscoHealthMonStatusTable,
       "ciscoHealthMonStatusEntry": ciscoHealthMonStatusEntry,
       "ciscoHealthMonStatusIndex": ciscoHealthMonStatusIndex,
       "ciscoHealthMonStatusType": ciscoHealthMonStatusType,
       "ciscoHealthMonShelfId": ciscoHealthMonShelfId,
       "ciscoHealthMonAddress": ciscoHealthMonAddress,
       "ciscoHealthMonDescr": ciscoHealthMonDescr,
       "ciscoHealthMonValue": ciscoHealthMonValue,
       "ciscoHealthMonThreshold": ciscoHealthMonThreshold,
       "ciscoHealthMonThresholdExceedCount": ciscoHealthMonThresholdExceedCount,
       "ciscoHealthMonCountTable": ciscoHealthMonCountTable,
       "ciscoHealthMonCountEntry": ciscoHealthMonCountEntry,
       "ciscoHealthMonCountIndex": ciscoHealthMonCountIndex,
       "ciscoHealthMonT1E1LinesUp": ciscoHealthMonT1E1LinesUp,
       "ciscoHealthMonT1E1LinesDown": ciscoHealthMonT1E1LinesDown,
       "ciscoHealthMonActiveDS0": ciscoHealthMonActiveDS0,
       "ciscoHealthMonTotalDS0": ciscoHealthMonTotalDS0,
       "ciscoHealthMonTotalModems": ciscoHealthMonTotalModems,
       "ciscoHealthMonModemsInUse": ciscoHealthMonModemsInUse,
       "ciscoHealthMonUnavailableModems": ciscoHealthMonUnavailableModems,
       "ciscoHealthMonIOMemUsed": ciscoHealthMonIOMemUsed,
       "ciscoHealthMonIOMemFree": ciscoHealthMonIOMemFree,
       "ciscoHealthMonCPUavgBusy5": ciscoHealthMonCPUavgBusy5,
       "ciscoHealthMonUtilEgressInOctet": ciscoHealthMonUtilEgressInOctet,
       "ciscoHealthMonUtilEgressOutOctet": ciscoHealthMonUtilEgressOutOctet,
       "ciscoHealthMonShelfLastUpdate": ciscoHealthMonShelfLastUpdate,
       "ciscoHealthMonNumShelves": ciscoHealthMonNumShelves,
       "ciscoHealthMonNumT1E1LinesUp": ciscoHealthMonNumT1E1LinesUp,
       "ciscoHealthMonNumT1E1LinesDown": ciscoHealthMonNumT1E1LinesDown,
       "ciscoHealthMonNumActiveDS0": ciscoHealthMonNumActiveDS0,
       "ciscoHealthMonNumTotalDS0": ciscoHealthMonNumTotalDS0,
       "ciscoHealthMonNumTotalModems": ciscoHealthMonNumTotalModems,
       "ciscoHealthMonNumModemsInUse": ciscoHealthMonNumModemsInUse,
       "ciscoHealthMonNumUnavailableModems": ciscoHealthMonNumUnavailableModems,
       "ciscoHealthMonMIBNotificationEnables": ciscoHealthMonMIBNotificationEnables,
       "ciscoHealthMonEnableNotification": ciscoHealthMonEnableNotification,
       "ciscoHealthMonMIBNotificationPrefix": ciscoHealthMonMIBNotificationPrefix,
       "ciscoHealthMonMIBNotifications": ciscoHealthMonMIBNotifications,
       "ciscoHealthMonNotification": ciscoHealthMonNotification,
       "cisco5800HealthMonMIBConformance": cisco5800HealthMonMIBConformance,
       "cisco5800HealthMonMIBCompliances": cisco5800HealthMonMIBCompliances,
       "cisco5800HealthMonMIBCompliance": cisco5800HealthMonMIBCompliance,
       "cisco5800HealthMonMIBGroups": cisco5800HealthMonMIBGroups,
       "cisco5800HealthMonMIBGroup": cisco5800HealthMonMIBGroup}
)
