# SNMP MIB module (CISCO-NBAR-PROTOCOL-DISCOVERY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NBAR-PROTOCOL-DISCOVERY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:52:50 2026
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

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoNbarProtocolDiscoveryMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244)
)
if mibBuilder.loadTexts:
    ciscoNbarProtocolDiscoveryMIB.setRevisions(
        ("2002-08-16 00:00",
         "2001-12-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoNbarProtocolDiscoveryMIB.setLastUpdated("200208160000Z")
if mibBuilder.loadTexts:
    ciscoNbarProtocolDiscoveryMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNbarProtocolDiscoveryMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-cnpd-mib@cisco.com")
if mibBuilder.loadTexts:
    ciscoNbarProtocolDiscoveryMIB.setDescription("Cisco NBAR Protocol Discovery MIB NBAR - Network Based Application Recognition is an intelligent classification engine that recognizes applications that are static (which use fixed TCP or UDP port numbers), and stateful (which dynamically assign TCP or UDP port numbers). Protocol Discovery - uses NBAR to show you the mix of applications currently running on the network. Key statistics are associated with each protocol. These statistics can be used to define traffic classes and QoS policies. Functionality: 1. To enable/disable Protocol Discovery per interface. 2. Display the protocols/applications which NBAR currently recognizes. 3. To display various Protocol Discovery statistics. 4. A configurable top N table which lists protocols using user defined criteria. 5. To configure notifications (traps) based on configurable statistic thresholds. 6. To maintain a history table of all notification events.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoPdProtocolIndex(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "An object which represents a unique identifier for a protocol or application which NBAR currently recognizes. The value of this object is defined in the cnpdSupportedProtocolsTable."


class CiscoPdProtocolName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "Name of an application or protocol, which NBAR is capable of recognizing. For example: ftp, vdolive and citrix."


class CiscoPdDataType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("bitRateIn", 1),
          ("bitRateOut", 2),
          ("bitRateSum", 3),
          ("byteCountIn", 4),
          ("byteCountOut", 5),
          ("byteCountSum", 6),
          ("packetCountIn", 7),
          ("packetCountOut", 8),
          ("packetCountSum", 9))
    )

    if mibBuilder.loadTexts:
        description = "These are the data types which NBAR can measure a particular protocol by. bitRateIn(1) - incoming bitrate. bitRateOut(2) - outgoing bitrate. bitRateSum(3) - sum of incoming and outgoing bitrate. byteCountIn(4) - incoming bytecount. byteCountOut(5) - outgoing bytecount. byteCountSum(6) - sum of incoming and outgoing bytecount. packetCountIn(7) - incoming packetcount. packetCountOut(8) - outgoing packetcount. packetCountSum(9) - sum of incoming and outgoing packetcount. UNITS: bitrate - unit is kilo bits per second bytecount - unit is bytes packetcount - unit is packets"


# MIB Managed Objects in the order of their OIDs

_CnpdMIBNotifications_ObjectIdentity = ObjectIdentity
cnpdMIBNotifications = _CnpdMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 0)
)
_CnpdMIBObjects_ObjectIdentity = ObjectIdentity
cnpdMIBObjects = _CnpdMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1)
)
_CnpdStatus_ObjectIdentity = ObjectIdentity
cnpdStatus = _CnpdStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 1)
)
_CnpdStatusTable_Object = MibTable
cnpdStatusTable = _CnpdStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cnpdStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cnpdStatusTable.setDescription("The cnpdStatusTable is used to enable and disable Protocol Discovery on an interface.")
_CnpdStatusEntry_Object = MibTableRow
cnpdStatusEntry = _CnpdStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 1, 1, 1)
)
cnpdStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cnpdStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnpdStatusEntry.setDescription("An entry in the cnpdStatusTable contains objects for enabling or disabling Protocol Discovery on a per interface basis.")
_CnpdStatusPdEnable_Type = TruthValue
_CnpdStatusPdEnable_Object = MibTableColumn
cnpdStatusPdEnable = _CnpdStatusPdEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 1, 1, 1, 1),
    _CnpdStatusPdEnable_Type()
)
cnpdStatusPdEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnpdStatusPdEnable.setStatus("current")
if mibBuilder.loadTexts:
    cnpdStatusPdEnable.setDescription("This object is used to enable or disable Protocol Discovery on an interface. If set to 'true' - Protocol Discovery is enabled on this Interface. If set to 'false' - Protocol Discovery is disabled on this Interface.")
_CnpdStatusLastUpdateTime_Type = TimeTicks
_CnpdStatusLastUpdateTime_Object = MibTableColumn
cnpdStatusLastUpdateTime = _CnpdStatusLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 1, 1, 1, 2),
    _CnpdStatusLastUpdateTime_Type()
)
cnpdStatusLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdStatusLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cnpdStatusLastUpdateTime.setDescription("The value of sysUpTime at the time Protocol Discovery was last enabled on an interface. If the interface does not have Protocol Discovery enabled this value is zero.")
_CnpdAllStats_ObjectIdentity = ObjectIdentity
cnpdAllStats = _CnpdAllStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2)
)
_CnpdAllStatsTable_Object = MibTable
cnpdAllStatsTable = _CnpdAllStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cnpdAllStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsTable.setDescription("The cnpdAllStatsTable contains all the statistics available for all the protocols/applications currently recognized by NBAR Protocol Discovery for a particular interface. In the event of an overflow, the 32 bit counters are not valid. There is no overflow support.")
_CnpdAllStatsEntry_Object = MibTableRow
cnpdAllStatsEntry = _CnpdAllStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1)
)
cnpdAllStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdAllStatsProtocolsIndex"),
)
if mibBuilder.loadTexts:
    cnpdAllStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsEntry.setDescription("An entry in the cnpdAllStatsTable table. This entry contains the statistics collected on all the protocols which NBAR classifies for a particular interface.")


class _CnpdAllStatsProtocolsIndex_Type(CiscoPdProtocolIndex):
    """Custom type cnpdAllStatsProtocolsIndex based on CiscoPdProtocolIndex"""
    subtypeSpec = CiscoPdProtocolIndex.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CnpdAllStatsProtocolsIndex_Type.__name__ = "CiscoPdProtocolIndex"
_CnpdAllStatsProtocolsIndex_Object = MibTableColumn
cnpdAllStatsProtocolsIndex = _CnpdAllStatsProtocolsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1, 1),
    _CnpdAllStatsProtocolsIndex_Type()
)
cnpdAllStatsProtocolsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnpdAllStatsProtocolsIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsProtocolsIndex.setDescription("An object which represents a unique identifier for a protocol or application which NBAR currently recognizes. This object is an index into the SupportedProtocolsTable where details of the protocol can be found.")
_CnpdAllStatsProtocolName_Type = CiscoPdProtocolName
_CnpdAllStatsProtocolName_Object = MibTableColumn
cnpdAllStatsProtocolName = _CnpdAllStatsProtocolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1, 2),
    _CnpdAllStatsProtocolName_Type()
)
cnpdAllStatsProtocolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdAllStatsProtocolName.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsProtocolName.setDescription("Name of the application or protocol, a unique textual string, assigned in the cnpdSupportedProtocolsTable.")
_CnpdAllStatsInPkts_Type = Counter32
_CnpdAllStatsInPkts_Object = MibTableColumn
cnpdAllStatsInPkts = _CnpdAllStatsInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1, 3),
    _CnpdAllStatsInPkts_Type()
)
cnpdAllStatsInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdAllStatsInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsInPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cnpdAllStatsInPkts.setDescription("The packet count of inbound packets as determined by Protocol Discovery.")
_CnpdAllStatsOutPkts_Type = Counter32
_CnpdAllStatsOutPkts_Object = MibTableColumn
cnpdAllStatsOutPkts = _CnpdAllStatsOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1, 4),
    _CnpdAllStatsOutPkts_Type()
)
cnpdAllStatsOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdAllStatsOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsOutPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cnpdAllStatsOutPkts.setDescription("The packet count of outbound packets as determined by Protocol Discovery.")
_CnpdAllStatsInBytes_Type = Counter32
_CnpdAllStatsInBytes_Object = MibTableColumn
cnpdAllStatsInBytes = _CnpdAllStatsInBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1, 5),
    _CnpdAllStatsInBytes_Type()
)
cnpdAllStatsInBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdAllStatsInBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsInBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cnpdAllStatsInBytes.setDescription("The byte count of inbound octets as determined by Protocol Discovery.")
_CnpdAllStatsOutBytes_Type = Counter32
_CnpdAllStatsOutBytes_Object = MibTableColumn
cnpdAllStatsOutBytes = _CnpdAllStatsOutBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1, 6),
    _CnpdAllStatsOutBytes_Type()
)
cnpdAllStatsOutBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdAllStatsOutBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsOutBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cnpdAllStatsOutBytes.setDescription("The byte count of outbound octets as determined by Protocol Discovery.")
_CnpdAllStatsHCInPkts_Type = Counter64
_CnpdAllStatsHCInPkts_Object = MibTableColumn
cnpdAllStatsHCInPkts = _CnpdAllStatsHCInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1, 7),
    _CnpdAllStatsHCInPkts_Type()
)
cnpdAllStatsHCInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdAllStatsHCInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsHCInPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cnpdAllStatsHCInPkts.setDescription("The packet count of inbound packets as determined by Protocol Discovery. This is the 64-bit (High Capacity) version of cnpdAllStatsInPkts.")
_CnpdAllStatsHCOutPkts_Type = Counter64
_CnpdAllStatsHCOutPkts_Object = MibTableColumn
cnpdAllStatsHCOutPkts = _CnpdAllStatsHCOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1, 8),
    _CnpdAllStatsHCOutPkts_Type()
)
cnpdAllStatsHCOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdAllStatsHCOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsHCOutPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cnpdAllStatsHCOutPkts.setDescription("The packet count of outbound packets as determined by Protocol Discovery. This is the 64-bit (High Capacity) version of cnpdAllStatsOutPkts.")
_CnpdAllStatsHCInBytes_Type = Counter64
_CnpdAllStatsHCInBytes_Object = MibTableColumn
cnpdAllStatsHCInBytes = _CnpdAllStatsHCInBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1, 9),
    _CnpdAllStatsHCInBytes_Type()
)
cnpdAllStatsHCInBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdAllStatsHCInBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsHCInBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cnpdAllStatsHCInBytes.setDescription("The byte count of inbound octets as determined by Protocol Discovery. This is the 64-bit (High Capacity) version of cnpdAllStatsInBytes.")
_CnpdAllStatsHCOutBytes_Type = Counter64
_CnpdAllStatsHCOutBytes_Object = MibTableColumn
cnpdAllStatsHCOutBytes = _CnpdAllStatsHCOutBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1, 10),
    _CnpdAllStatsHCOutBytes_Type()
)
cnpdAllStatsHCOutBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdAllStatsHCOutBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsHCOutBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cnpdAllStatsHCOutBytes.setDescription("The byte count of outbound octets as determined by Protocol Discovery. This is the 64-bit (High Capacity) version of cnpdAllStatsOutBytes.")


class _CnpdAllStatsInBitRate_Type(Unsigned32):
    """Custom type cnpdAllStatsInBitRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CnpdAllStatsInBitRate_Type.__name__ = "Unsigned32"
_CnpdAllStatsInBitRate_Object = MibTableColumn
cnpdAllStatsInBitRate = _CnpdAllStatsInBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1, 11),
    _CnpdAllStatsInBitRate_Type()
)
cnpdAllStatsInBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdAllStatsInBitRate.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsInBitRate.setUnits("kilo bits per second")
if mibBuilder.loadTexts:
    cnpdAllStatsInBitRate.setDescription("The inbound bit rate as determined by Protocol Discovery.")


class _CnpdAllStatsOutBitRate_Type(Unsigned32):
    """Custom type cnpdAllStatsOutBitRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CnpdAllStatsOutBitRate_Type.__name__ = "Unsigned32"
_CnpdAllStatsOutBitRate_Object = MibTableColumn
cnpdAllStatsOutBitRate = _CnpdAllStatsOutBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 2, 1, 1, 12),
    _CnpdAllStatsOutBitRate_Type()
)
cnpdAllStatsOutBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdAllStatsOutBitRate.setStatus("current")
if mibBuilder.loadTexts:
    cnpdAllStatsOutBitRate.setUnits("kilo bits per second")
if mibBuilder.loadTexts:
    cnpdAllStatsOutBitRate.setDescription("The outbound bit rate as determined by Protocol Discovery.")
_CnpdTopNConfig_ObjectIdentity = ObjectIdentity
cnpdTopNConfig = _CnpdTopNConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 3)
)
_CnpdTopNConfigTable_Object = MibTable
cnpdTopNConfigTable = _CnpdTopNConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cnpdTopNConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNConfigTable.setDescription("The cnpdTopNConfigTable is used to configure cnpdTopNStatsTable's.")
_CnpdTopNConfigEntry_Object = MibTableRow
cnpdTopNConfigEntry = _CnpdTopNConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 3, 1, 1)
)
cnpdTopNConfigEntry.setIndexNames(
    (0, "CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNConfigIndex"),
)
if mibBuilder.loadTexts:
    cnpdTopNConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNConfigEntry.setDescription("This entry provides the objects to configure and thus initiate the generation of a cnpdTopNStatsTable..")


class _CnpdTopNConfigIndex_Type(Unsigned32):
    """Custom type cnpdTopNConfigIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_CnpdTopNConfigIndex_Type.__name__ = "Unsigned32"
_CnpdTopNConfigIndex_Object = MibTableColumn
cnpdTopNConfigIndex = _CnpdTopNConfigIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 3, 1, 1, 1),
    _CnpdTopNConfigIndex_Type()
)
cnpdTopNConfigIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnpdTopNConfigIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNConfigIndex.setDescription("A monotonically increasing integer which uniquely identifies a cnpdTopNConfigEntry in the cnpdTopNConfigTable.")
_CnpdTopNConfigIfIndex_Type = InterfaceIndex
_CnpdTopNConfigIfIndex_Object = MibTableColumn
cnpdTopNConfigIfIndex = _CnpdTopNConfigIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 3, 1, 1, 2),
    _CnpdTopNConfigIfIndex_Type()
)
cnpdTopNConfigIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdTopNConfigIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNConfigIfIndex.setDescription("This object allows the management station to select the interface, which Protocol Discovery is running on, to be used to create this cnpdTopNConfigEntry.")


class _CnpdTopNConfigStatsSelect_Type(CiscoPdDataType):
    """Custom type cnpdTopNConfigStatsSelect based on CiscoPdDataType"""
    defaultValue = 6


_CnpdTopNConfigStatsSelect_Type.__name__ = "CiscoPdDataType"
_CnpdTopNConfigStatsSelect_Object = MibTableColumn
cnpdTopNConfigStatsSelect = _CnpdTopNConfigStatsSelect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 3, 1, 1, 3),
    _CnpdTopNConfigStatsSelect_Type()
)
cnpdTopNConfigStatsSelect.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdTopNConfigStatsSelect.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNConfigStatsSelect.setDescription("This object allows the management station to select the statistic used to base the order of the top-n table on. For example: a cnpdTopNConfigStatsSelect of bitRateSum means order this table based on each applications/protocols combined in and out bitrate.")


class _CnpdTopNConfigSampleTime_Type(Unsigned32):
    """Custom type cnpdTopNConfigSampleTime based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2048),
    )


_CnpdTopNConfigSampleTime_Type.__name__ = "Unsigned32"
_CnpdTopNConfigSampleTime_Object = MibTableColumn
cnpdTopNConfigSampleTime = _CnpdTopNConfigSampleTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 3, 1, 1, 4),
    _CnpdTopNConfigSampleTime_Type()
)
cnpdTopNConfigSampleTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdTopNConfigSampleTime.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNConfigSampleTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cnpdTopNConfigSampleTime.setDescription("If the cnpdTopNConfigStatsSelect is bitRateIn, bitRateOut or bitRateSum, then this value is the interval in seconds that the bitrate is sampled. This has no effect if the cnpdTopNConfigStatsSelect is byte or packet based. When this object is modified by the management station, a new sample period is started regardless of whether the original cnpdTopNConfigSampleTime was finished.")


class _CnpdTopNConfigRequestedSize_Type(Unsigned32):
    """Custom type cnpdTopNConfigRequestedSize based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 500),
    )


_CnpdTopNConfigRequestedSize_Type.__name__ = "Unsigned32"
_CnpdTopNConfigRequestedSize_Object = MibTableColumn
cnpdTopNConfigRequestedSize = _CnpdTopNConfigRequestedSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 3, 1, 1, 5),
    _CnpdTopNConfigRequestedSize_Type()
)
cnpdTopNConfigRequestedSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdTopNConfigRequestedSize.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNConfigRequestedSize.setDescription("The requested size of the associated cnpdTopNStatsTable entry. For example a cnpdTopNConfigRequestedSize of 20 indicates the management station wants to create an associated cnpdTopNStatsTable entry of 20 protocol/application's")


class _CnpdTopNConfigGrantedSize_Type(Unsigned32):
    """Custom type cnpdTopNConfigGrantedSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 500),
    )


_CnpdTopNConfigGrantedSize_Type.__name__ = "Unsigned32"
_CnpdTopNConfigGrantedSize_Object = MibTableColumn
cnpdTopNConfigGrantedSize = _CnpdTopNConfigGrantedSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 3, 1, 1, 6),
    _CnpdTopNConfigGrantedSize_Type()
)
cnpdTopNConfigGrantedSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdTopNConfigGrantedSize.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNConfigGrantedSize.setDescription("The actual size of the associated cnpdTopNStatsTable entry. The reason this may differ from cnpdTopNConfigRequestedSize is because a management station may request a number of protocols that is greater than the number of protocols actually found by Protocol Discovery.")
_CnpdTopNConfigTime_Type = TimeTicks
_CnpdTopNConfigTime_Object = MibTableColumn
cnpdTopNConfigTime = _CnpdTopNConfigTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 3, 1, 1, 7),
    _CnpdTopNConfigTime_Type()
)
cnpdTopNConfigTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdTopNConfigTime.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNConfigTime.setDescription("The value of sysUpTime when the associated cnpdTopNStatsTable entry was created.")
_CnpdTopNConfigStatus_Type = RowStatus
_CnpdTopNConfigStatus_Object = MibTableColumn
cnpdTopNConfigStatus = _CnpdTopNConfigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 3, 1, 1, 8),
    _CnpdTopNConfigStatus_Type()
)
cnpdTopNConfigStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdTopNConfigStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNConfigStatus.setDescription("This object is used to create or delete the row entry in cnpdTopNConfigTable. When creating a row entry the management station is required to specify a value for cnpdTopNConfigIfIndex only. 'notReady' means that a row exists but either it has no valid IfIndex or it has not been set to createAndGo or active. 'active' means that a createAndGo or active has been issued, AND a valid ifIndex exists. Therefore if a row is 'active' it means a TopNStats entry has been generated. If you set an 'active' row to createAndWait it will get the status 'notReady'. If you set any row to 'notReady' - it will go to the 'notReadystate'. If you set any row to 'notInService' - it will go to the 'notInService' state and the corresponding TopNStatsEntry will be deleted. The same TopNConfig entry can be re-used without changes by setting it to 'active'. The corresponding TopStatsTable entry will be regenerated. This can be used by the NMS to poll a particular TopNConfig Entry. Changes to an existing TopNConfig entry can be made by setting the status to 'createAndWait' and changing the necessary objects. Setting it to 'createAndGo' or 'active' will cause the corresponding TopNStats entry to be regenerated.")
_CnpdTopNStats_ObjectIdentity = ObjectIdentity
cnpdTopNStats = _CnpdTopNStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 4)
)
_CnpdTopNStatsTable_Object = MibTable
cnpdTopNStatsTable = _CnpdTopNStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cnpdTopNStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNStatsTable.setDescription("A cnpdTopNStatsTable describes an ordered list of protocols.")
_CnpdTopNStatsEntry_Object = MibTableRow
cnpdTopNStatsEntry = _CnpdTopNStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 4, 1, 1)
)
cnpdTopNStatsEntry.setIndexNames(
    (0, "CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNConfigIndex"),
    (0, "CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNStatsIndex"),
)
if mibBuilder.loadTexts:
    cnpdTopNStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNStatsEntry.setDescription("This entry is used to store a set of objects which describe a cnpdTopNStatsTable. A cnpdTopNStatsTable is a number of protocols and statistics sorted according to the criteria in the associated cnpdTopNConfigEntry. Therefore a cnpdTopNStatsTable can differ in content and size according to what was configured in the associated cnpdTopNConfigTableEntry.")


class _CnpdTopNStatsIndex_Type(Unsigned32):
    """Custom type cnpdTopNStatsIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 500),
    )


_CnpdTopNStatsIndex_Type.__name__ = "Unsigned32"
_CnpdTopNStatsIndex_Object = MibTableColumn
cnpdTopNStatsIndex = _CnpdTopNStatsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 4, 1, 1, 1),
    _CnpdTopNStatsIndex_Type()
)
cnpdTopNStatsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnpdTopNStatsIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNStatsIndex.setDescription("A monotonically increasing integer which uniquely identifies a cnpdTopNStatsEntry in the cnpdTopNStatsTable.")
_CnpdTopNStatsProtocolName_Type = CiscoPdProtocolName
_CnpdTopNStatsProtocolName_Object = MibTableColumn
cnpdTopNStatsProtocolName = _CnpdTopNStatsProtocolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 4, 1, 1, 2),
    _CnpdTopNStatsProtocolName_Type()
)
cnpdTopNStatsProtocolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdTopNStatsProtocolName.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNStatsProtocolName.setDescription("Name of the application or protocol, a unique textual string, assigned in the cnpdSupportedProtocolsTable.")
_CnpdTopNStatsRate_Type = Counter32
_CnpdTopNStatsRate_Object = MibTableColumn
cnpdTopNStatsRate = _CnpdTopNStatsRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 4, 1, 1, 3),
    _CnpdTopNStatsRate_Type()
)
cnpdTopNStatsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdTopNStatsRate.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNStatsRate.setDescription("The amount of change in the selected statistic during this sampling interval. The selected statistic is the cnpdTopNConfigStatsSelect from the associated cnpdTopNConfigStatsEntry.")
_CnpdTopNStatsHCRate_Type = Counter64
_CnpdTopNStatsHCRate_Object = MibTableColumn
cnpdTopNStatsHCRate = _CnpdTopNStatsHCRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 4, 1, 1, 4),
    _CnpdTopNStatsHCRate_Type()
)
cnpdTopNStatsHCRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdTopNStatsHCRate.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNStatsHCRate.setDescription("The amount of change in the selected statistic during this sampling interval. The selected statistic is the cnpdTopNConfigStatsSelect from the associated cnpdTopNConfigStatsEntry. This is the 64-bit (High Capacity) version of cnpdTopNStatsRate.")
_CnpdThresholdConfig_ObjectIdentity = ObjectIdentity
cnpdThresholdConfig = _CnpdThresholdConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5)
)
_CnpdThresholdConfigTable_Object = MibTable
cnpdThresholdConfigTable = _CnpdThresholdConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cnpdThresholdConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigTable.setDescription("The cnpdThresholdConfigTable allows the management station to create thresholds for the purpose of sending notifications if breached, and creating a history of breached thresholds.")
_CnpdThresholdConfigEntry_Object = MibTableRow
cnpdThresholdConfigEntry = _CnpdThresholdConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1, 1)
)
cnpdThresholdConfigEntry.setIndexNames(
    (0, "CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigIndex"),
)
if mibBuilder.loadTexts:
    cnpdThresholdConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigEntry.setDescription("This entry contains configuration information to set thresholds for the purpose of notifications. The management station is allowed to set thresholds on individual statistics for individual protocols on an interface. If the threshold is breached by the protocol statistic, a new event is written to the cnpdThresholdHistoryTable, which in turn will generate a Notification Event. This function has a hysteresis mechanism to limit the generation of events. This mechanism generates one event as a threshold is crossed in the appropriate direction. No more events are generated for that threshold until the opposite threshold is crossed. This stops repeated Notification events being generated each time the value is sampled, when the value is above the threshold. Instead one notification is sent when the threshold is breached and one notification when the statistic drops below the threshold value again.")


class _CnpdThresholdConfigIndex_Type(Unsigned32):
    """Custom type cnpdThresholdConfigIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CnpdThresholdConfigIndex_Type.__name__ = "Unsigned32"
_CnpdThresholdConfigIndex_Object = MibTableColumn
cnpdThresholdConfigIndex = _CnpdThresholdConfigIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1, 1, 1),
    _CnpdThresholdConfigIndex_Type()
)
cnpdThresholdConfigIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnpdThresholdConfigIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigIndex.setDescription("A monotonically increasing integer which uniquely identifies an entry in the cnpdThresholdConfigTable.")
_CnpdThresholdConfigIfIndex_Type = InterfaceIndex
_CnpdThresholdConfigIfIndex_Object = MibTableColumn
cnpdThresholdConfigIfIndex = _CnpdThresholdConfigIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1, 1, 2),
    _CnpdThresholdConfigIfIndex_Type()
)
cnpdThresholdConfigIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdThresholdConfigIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigIfIndex.setDescription("This object allows the management station to select the interface, which Protocol Discovery is running on, to be used to create this cnpdThresholdConfigTable entry.")


class _CnpdThresholdConfigInterval_Type(Unsigned32):
    """Custom type cnpdThresholdConfigInterval based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2048),
    )


_CnpdThresholdConfigInterval_Type.__name__ = "Unsigned32"
_CnpdThresholdConfigInterval_Object = MibTableColumn
cnpdThresholdConfigInterval = _CnpdThresholdConfigInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1, 1, 3),
    _CnpdThresholdConfigInterval_Type()
)
cnpdThresholdConfigInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdThresholdConfigInterval.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cnpdThresholdConfigInterval.setDescription("The interval in seconds over which the data is sampled and compared with cnpdThresholdConfigRising and cnpdThresholdConfigFalling thresholds.")


class _CnpdThresholdConfigSampleType_Type(Integer32):
    """Custom type cnpdThresholdConfigSampleType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("absoluteValue", 1),
          ("deltaValue", 2))
    )


_CnpdThresholdConfigSampleType_Type.__name__ = "Integer32"
_CnpdThresholdConfigSampleType_Object = MibTableColumn
cnpdThresholdConfigSampleType = _CnpdThresholdConfigSampleType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1, 1, 4),
    _CnpdThresholdConfigSampleType_Type()
)
cnpdThresholdConfigSampleType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdThresholdConfigSampleType.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigSampleType.setDescription("The method of sampling the selected statistic and calculating the value to be compared against cnpdThresholdConfigRising or cnpdThresholdConfigFalling thresholds. If the value of this object is absoluteValue(1), the value at the end of the sampling interval cnpdThresholdConfigInterval, will be compared with the cnpdThresholdConfigRising and cnpdThresholdConfigFalling thresholds. In this mode, when cnpdThresholdConfigStatsSelect is byte or packet based, a maximum of two cnpdThresholdHistory entries will be created per application, as these byte and packet counts monotonically increase from zero. If the value of this object is deltaValue(2), the difference between the samples at the beginning and end of the cnpdThresholdConfigInterval will be compared with the cnpdThresholdConfigRising and cnpdThresholdConfigFalling thresholds. Because the difference in the previous and current samples are compared over the sample period cnpdThresholdConfigInterval, this mode provides more granularity to the thresholds because the NMS is now provided with the gradient or change in the cnpdThresholdConfigStatsSelect. Note that even though the sample value is monotonically increasing for byte and packet counts, cnpdThresholdConfigSampleType set to deltaValue, can generate falling cnpdThresholdHistory entries, because the gradient can be lower than the cnpdThresholdConfigFalling value.")


class _CnpdThresholdConfigProtocol_Type(CiscoPdProtocolIndex):
    """Custom type cnpdThresholdConfigProtocol based on CiscoPdProtocolIndex"""
    subtypeSpec = CiscoPdProtocolIndex.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CnpdThresholdConfigProtocol_Type.__name__ = "CiscoPdProtocolIndex"
_CnpdThresholdConfigProtocol_Object = MibTableColumn
cnpdThresholdConfigProtocol = _CnpdThresholdConfigProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1, 1, 5),
    _CnpdThresholdConfigProtocol_Type()
)
cnpdThresholdConfigProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdThresholdConfigProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigProtocol.setDescription("The application or protocol which the management station wishes to configure a threshold on. This object is an index into the SupportedProtocolsTable where details of the protocol can be found. If cnpdThresholdConfigProtocolAny is set to TRUE this value will be ignored. If it is set to FALSE, then cnpdThresholdConfigProtocol will be the only protocol that is checked to see if it has breached the threshold.")


class _CnpdThresholdConfigProtocolAny_Type(TruthValue):
    """Custom type cnpdThresholdConfigProtocolAny based on TruthValue"""
    defaultValue = 1


_CnpdThresholdConfigProtocolAny_Type.__name__ = "TruthValue"
_CnpdThresholdConfigProtocolAny_Object = MibTableColumn
cnpdThresholdConfigProtocolAny = _CnpdThresholdConfigProtocolAny_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1, 1, 6),
    _CnpdThresholdConfigProtocolAny_Type()
)
cnpdThresholdConfigProtocolAny.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdThresholdConfigProtocolAny.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigProtocolAny.setDescription("If set to 'true' - this threshold is configured to check for any protocol which meets the threshold criteria. This means that multiple protocols can generate ThresholdHistoryTable entries. Each protocol is subject to the hysterisis mechanism. If set to 'false' - this threshold is configured to check for the protocol which meets the threshold criteria referred to by cnpdThresholdConfigProtocol.")


class _CnpdThresholdConfigStatsSelect_Type(CiscoPdDataType):
    """Custom type cnpdThresholdConfigStatsSelect based on CiscoPdDataType"""
    defaultValue = 3


_CnpdThresholdConfigStatsSelect_Type.__name__ = "CiscoPdDataType"
_CnpdThresholdConfigStatsSelect_Object = MibTableColumn
cnpdThresholdConfigStatsSelect = _CnpdThresholdConfigStatsSelect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1, 1, 7),
    _CnpdThresholdConfigStatsSelect_Type()
)
cnpdThresholdConfigStatsSelect.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdThresholdConfigStatsSelect.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigStatsSelect.setDescription("This object allows the management station to select the statistic used to base the threshold on. For example a cnpdThresholdConfigStatsSelect of bitRateSum means cnpdThresholdConfigRising and cnpdThresholdConfigFalling are values based on the combined value of in and out bitrates.")


class _CnpdThresholdConfigStartup_Type(Integer32):
    """Custom type cnpdThresholdConfigStartup based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("rising", 1),
          ("falling", 2),
          ("risingOrFalling", 3))
    )


_CnpdThresholdConfigStartup_Type.__name__ = "Integer32"
_CnpdThresholdConfigStartup_Object = MibTableColumn
cnpdThresholdConfigStartup = _CnpdThresholdConfigStartup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1, 1, 8),
    _CnpdThresholdConfigStartup_Type()
)
cnpdThresholdConfigStartup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdThresholdConfigStartup.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigStartup.setDescription("This controls the type of notification that is sent when this threshold entry is first enabled. Because there is no previous sampling history, choosing one of these options determines the type of notification generated - Rising or Falling. If the first sample after this entry is enabled is greater than or equal to cnpdThresholdConfigRising and this object is equal to rising(1) or risingOrFalling(3), then a single rising notification will be generated. If the first sample after this entry is enabled is less than or equal to cnpdThresholdConfigFalling and this object is equal to falling(2) or risingOrFalling(3), then a single falling notification will be generated.")


class _CnpdThresholdConfigRising_Type(Unsigned32):
    """Custom type cnpdThresholdConfigRising based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CnpdThresholdConfigRising_Type.__name__ = "Unsigned32"
_CnpdThresholdConfigRising_Object = MibTableColumn
cnpdThresholdConfigRising = _CnpdThresholdConfigRising_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1, 1, 9),
    _CnpdThresholdConfigRising_Type()
)
cnpdThresholdConfigRising.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdThresholdConfigRising.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigRising.setDescription("This is the threshold object which the managment station sets to determine if it gets breached. It indicates the statistic being sampled was rising. When the current sample is greater than or equal to this object, and the value at the last sampling interval was less than this object (in other words the value is rising), an entry in the cnpdThresholdHistoryTable will be created. After a rising event is generated, another such event will not be generated until the sampled value falls below this threshold and reaches the cnpdThresholdConfigFalling value. This ensures that samples which are taken after a cnpdThresholdConfigRising threshold event has been created, do not create further thresholds and therefore notifications, until the cnpdThresholdConfigFalling threshold has been met. Thus a very short cnpdThresholdConfigInterval can be chosen without risk of multiple notifications for the same threshold breach condition.")


class _CnpdThresholdConfigFalling_Type(Unsigned32):
    """Custom type cnpdThresholdConfigFalling based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CnpdThresholdConfigFalling_Type.__name__ = "Unsigned32"
_CnpdThresholdConfigFalling_Object = MibTableColumn
cnpdThresholdConfigFalling = _CnpdThresholdConfigFalling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1, 1, 10),
    _CnpdThresholdConfigFalling_Type()
)
cnpdThresholdConfigFalling.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdThresholdConfigFalling.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigFalling.setDescription("This is the threshold object which the management station sets to determine if it gets breached. It indicates the statistic being sampled was falling. When current sample is less than or equal to this object, and the value at the last sampling interval was greater than this object (in other words the value is falling), an entry in the cnpdThresholdHistoryTable will be created. After a falling event is generated, another such event will not be generated until the sampled value rises above this object and reaches the cnpdThresholdConfigRising value.")
_CnpdThresholdConfigStatus_Type = RowStatus
_CnpdThresholdConfigStatus_Object = MibTableColumn
cnpdThresholdConfigStatus = _CnpdThresholdConfigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 5, 1, 1, 12),
    _CnpdThresholdConfigStatus_Type()
)
cnpdThresholdConfigStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpdThresholdConfigStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdConfigStatus.setDescription("This object is used to create or delete the row entry in cnpdThresholdConfigTable. When creating a row entry the management station is required to specify a value for cnpdThresholdConfigIfIndex, cnpdThresholdConfigRising and cnpdThresholdConfigFalling. 'active' means that a createAndGo or active has been issued, AND a valid ifIndex exists. And therefore if a row is 'active' it means a ThresholdHistory entry may have been generated if the value was breached. If you set an 'active' row to 'createAndWait' - it will in fact get the status 'notReady'. Likewise if you set any row to 'notInService' or 'notReady' it will go to the 'notReady' state.")
_CnpdThresholdHistory_ObjectIdentity = ObjectIdentity
cnpdThresholdHistory = _CnpdThresholdHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 6)
)
_CnpdThresholdHistoryTable_Object = MibTable
cnpdThresholdHistoryTable = _CnpdThresholdHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cnpdThresholdHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryTable.setDescription("The Threshold History table. Notifications are unreliable so this table provides a history of the last 5000 threshold breached events. A notification can be traced back to its cnpdThresholdHistoryEntry.")
_CnpdThresholdHistoryEntry_Object = MibTableRow
cnpdThresholdHistoryEntry = _CnpdThresholdHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 6, 1, 1)
)
cnpdThresholdHistoryEntry.setIndexNames(
    (0, "CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdHistoryIndex"),
)
if mibBuilder.loadTexts:
    cnpdThresholdHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryEntry.setDescription("This entry is created each time a threshold is breached. Thus there is not necessarily a one to one relationship to cnpdThresholdConfigTable as not every Threshold configured will be breached.")


class _CnpdThresholdHistoryIndex_Type(Unsigned32):
    """Custom type cnpdThresholdHistoryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CnpdThresholdHistoryIndex_Type.__name__ = "Unsigned32"
_CnpdThresholdHistoryIndex_Object = MibTableColumn
cnpdThresholdHistoryIndex = _CnpdThresholdHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 6, 1, 1, 1),
    _CnpdThresholdHistoryIndex_Type()
)
cnpdThresholdHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryIndex.setDescription("A monotonically increasing integer which uniquely identifies this cnpdThresholdHistoryEntry in the cnpdThresholdHistory table.")


class _CnpdThresholdHistoryConfigIndex_Type(Unsigned32):
    """Custom type cnpdThresholdHistoryConfigIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CnpdThresholdHistoryConfigIndex_Type.__name__ = "Unsigned32"
_CnpdThresholdHistoryConfigIndex_Object = MibTableColumn
cnpdThresholdHistoryConfigIndex = _CnpdThresholdHistoryConfigIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 6, 1, 1, 2),
    _CnpdThresholdHistoryConfigIndex_Type()
)
cnpdThresholdHistoryConfigIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryConfigIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryConfigIndex.setDescription("The cnpdThresholdConfigTable entry which generated this entry. Using this object the management station can backtrack to the appropriate cnpdThresholdConfigEntry.")


class _CnpdThresholdHistoryValue_Type(Unsigned32):
    """Custom type cnpdThresholdHistoryValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CnpdThresholdHistoryValue_Type.__name__ = "Unsigned32"
_CnpdThresholdHistoryValue_Object = MibTableColumn
cnpdThresholdHistoryValue = _CnpdThresholdHistoryValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 6, 1, 1, 3),
    _CnpdThresholdHistoryValue_Type()
)
cnpdThresholdHistoryValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryValue.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryValue.setDescription("The actual value of the statistic when the sampling was made.")


class _CnpdThresholdHistoryType_Type(Integer32):
    """Custom type cnpdThresholdHistoryType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("risingBreach", 1),
          ("fallingBreach", 2))
    )


_CnpdThresholdHistoryType_Type.__name__ = "Integer32"
_CnpdThresholdHistoryType_Object = MibTableColumn
cnpdThresholdHistoryType = _CnpdThresholdHistoryType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 6, 1, 1, 4),
    _CnpdThresholdHistoryType_Type()
)
cnpdThresholdHistoryType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryType.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryType.setDescription("Describes whether this is an event caused by a rising or falling threshold breach.")
_CnpdThresholdHistoryTime_Type = TimeTicks
_CnpdThresholdHistoryTime_Object = MibTableColumn
cnpdThresholdHistoryTime = _CnpdThresholdHistoryTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 6, 1, 1, 5),
    _CnpdThresholdHistoryTime_Type()
)
cnpdThresholdHistoryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryTime.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryTime.setDescription("The value of sysUpTime of the running configuration when the event occurred.")


class _CnpdThresholdHistoryProtocol_Type(CiscoPdProtocolIndex):
    """Custom type cnpdThresholdHistoryProtocol based on CiscoPdProtocolIndex"""
    subtypeSpec = CiscoPdProtocolIndex.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CnpdThresholdHistoryProtocol_Type.__name__ = "CiscoPdProtocolIndex"
_CnpdThresholdHistoryProtocol_Object = MibTableColumn
cnpdThresholdHistoryProtocol = _CnpdThresholdHistoryProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 6, 1, 1, 6),
    _CnpdThresholdHistoryProtocol_Type()
)
cnpdThresholdHistoryProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryProtocol.setDescription("The application or protocol which the management station configured a threshold on. This object is an index into the SupportedProtocolsTable where details of the protocol can be found.")
_CnpdThresholdHistoryStatsSelect_Type = CiscoPdDataType
_CnpdThresholdHistoryStatsSelect_Object = MibTableColumn
cnpdThresholdHistoryStatsSelect = _CnpdThresholdHistoryStatsSelect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 6, 1, 1, 7),
    _CnpdThresholdHistoryStatsSelect_Type()
)
cnpdThresholdHistoryStatsSelect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryStatsSelect.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdHistoryStatsSelect.setDescription("This is the statistic used to base the threshold on.")
_CnpdNotificationsConfig_ObjectIdentity = ObjectIdentity
cnpdNotificationsConfig = _CnpdNotificationsConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 7)
)


class _CnpdNotificationsEnable_Type(TruthValue):
    """Custom type cnpdNotificationsEnable based on TruthValue"""
    defaultValue = 2


_CnpdNotificationsEnable_Type.__name__ = "TruthValue"
_CnpdNotificationsEnable_Object = MibScalar
cnpdNotificationsEnable = _CnpdNotificationsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 7, 1),
    _CnpdNotificationsEnable_Type()
)
cnpdNotificationsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnpdNotificationsEnable.setStatus("current")
if mibBuilder.loadTexts:
    cnpdNotificationsEnable.setDescription("This object is used to enable or disable Notifications on a global basis. If set to 'true' - Notifications are enabled. If set to 'false' - Notifications are disabled.")
_CnpdSupportedProtocols_ObjectIdentity = ObjectIdentity
cnpdSupportedProtocols = _CnpdSupportedProtocols_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 8)
)
_CnpdSupportedProtocolsTable_Object = MibTable
cnpdSupportedProtocolsTable = _CnpdSupportedProtocolsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cnpdSupportedProtocolsTable.setStatus("current")
if mibBuilder.loadTexts:
    cnpdSupportedProtocolsTable.setDescription("The Supported Protocols table lists all the protocols and applications which NBAR is currently capable of recognizing.")
_CnpdSupportedProtocolsEntry_Object = MibTableRow
cnpdSupportedProtocolsEntry = _CnpdSupportedProtocolsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 8, 1, 1)
)
cnpdSupportedProtocolsEntry.setIndexNames(
    (0, "CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdSupportedProtocolsIndex"),
)
if mibBuilder.loadTexts:
    cnpdSupportedProtocolsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnpdSupportedProtocolsEntry.setDescription("A entry in the Supported Protocols table reflecting key information about a protocol.")


class _CnpdSupportedProtocolsIndex_Type(CiscoPdProtocolIndex):
    """Custom type cnpdSupportedProtocolsIndex based on CiscoPdProtocolIndex"""
    subtypeSpec = CiscoPdProtocolIndex.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CnpdSupportedProtocolsIndex_Type.__name__ = "CiscoPdProtocolIndex"
_CnpdSupportedProtocolsIndex_Object = MibTableColumn
cnpdSupportedProtocolsIndex = _CnpdSupportedProtocolsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 8, 1, 1, 1),
    _CnpdSupportedProtocolsIndex_Type()
)
cnpdSupportedProtocolsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnpdSupportedProtocolsIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnpdSupportedProtocolsIndex.setDescription("A unique identifier of a row in this table. Thus it also represents a unique identifier for a protocol or application which NBAR currently recognizes.")
_CnpdSupportedProtocolsName_Type = CiscoPdProtocolName
_CnpdSupportedProtocolsName_Object = MibTableColumn
cnpdSupportedProtocolsName = _CnpdSupportedProtocolsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 1, 8, 1, 1, 2),
    _CnpdSupportedProtocolsName_Type()
)
cnpdSupportedProtocolsName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpdSupportedProtocolsName.setStatus("current")
if mibBuilder.loadTexts:
    cnpdSupportedProtocolsName.setDescription("This object reflects the valid string of a protocol or application which NBAR currently recognizes.")
_CnpdMIBConformance_ObjectIdentity = ObjectIdentity
cnpdMIBConformance = _CnpdMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 2)
)
_CnpdMIBCompliances_ObjectIdentity = ObjectIdentity
cnpdMIBCompliances = _CnpdMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 2, 1)
)
_CnpdMIBGroups_ObjectIdentity = ObjectIdentity
cnpdMIBGroups = _CnpdMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 2, 2)
)

# Managed Objects groups

cnpdStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 2, 2, 1)
)
cnpdStatsGroup.setObjects(
      *(("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdStatusPdEnable"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdStatusLastUpdateTime"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdAllStatsProtocolName"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdAllStatsInPkts"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdAllStatsOutPkts"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdAllStatsInBytes"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdAllStatsOutBytes"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdAllStatsHCInPkts"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdAllStatsHCOutPkts"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdAllStatsHCInBytes"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdAllStatsHCOutBytes"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdAllStatsInBitRate"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdAllStatsOutBitRate"))
)
if mibBuilder.loadTexts:
    cnpdStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnpdStatsGroup.setDescription("Required objects to provide protocol application discovery info.")

cnpdTopNGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 2, 2, 2)
)
cnpdTopNGroup.setObjects(
      *(("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNConfigIfIndex"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNConfigStatsSelect"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNConfigRequestedSize"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNConfigSampleTime"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNConfigGrantedSize"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNConfigTime"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNConfigStatus"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNStatsProtocolName"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNStatsRate"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNStatsHCRate"))
)
if mibBuilder.loadTexts:
    cnpdTopNGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnpdTopNGroup.setDescription("The set of objects supported to record notification events.")

cnpdThresholdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 2, 2, 3)
)
cnpdThresholdGroup.setObjects(
      *(("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigIfIndex"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigInterval"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigSampleType"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigProtocol"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigStatsSelect"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigProtocolAny"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigStartup"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigRising"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigFalling"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigStatus"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdHistoryConfigIndex"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdHistoryValue"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdHistoryType"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdHistoryTime"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdHistoryProtocol"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdHistoryStatsSelect"))
)
if mibBuilder.loadTexts:
    cnpdThresholdGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnpdThresholdGroup.setDescription("The set of objects supported to record notification events.")

cnpdMIBNotificationsConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 2, 2, 5)
)
cnpdMIBNotificationsConfigGroup.setObjects(
    ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdNotificationsEnable")
)
if mibBuilder.loadTexts:
    cnpdMIBNotificationsConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnpdMIBNotificationsConfigGroup.setDescription("The set of notification configuration events.")

cnpdSupportedProtocolsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 2, 2, 6)
)
cnpdSupportedProtocolsGroup.setObjects(
    ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdSupportedProtocolsName")
)
if mibBuilder.loadTexts:
    cnpdSupportedProtocolsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnpdSupportedProtocolsGroup.setDescription("The set of objects describing a protocol or application.")


# Notification objects

cnpdThresholdRisingEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 0, 1)
)
cnpdThresholdRisingEvent.setObjects(
      *(("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigIfIndex"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigStatsSelect"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdHistoryValue"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigRising"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigProtocol"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdHistoryTime"))
)
if mibBuilder.loadTexts:
    cnpdThresholdRisingEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cnpdThresholdRisingEvent.setDescription("A cnpdThresholdRisingEvent is sent whenever a notification entry crosses its rising threshold and generates an event that is added to the cnpdThresholdHistoryTable.")

cnpdThresholdFallingEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 0, 2)
)
cnpdThresholdFallingEvent.setObjects(
      *(("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigIfIndex"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigStatsSelect"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdHistoryValue"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigFalling"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdConfigProtocol"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdHistoryTime"))
)
if mibBuilder.loadTexts:
    cnpdThresholdFallingEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cnpdThresholdFallingEvent.setDescription("A cnpdThresholdConfigFallingEvent is sent whenever a notification entry crosses its falling threshold and generates an event that is added to the cnpdThresholdHistoryTable.")


# Notifications groups

cnpdMIBNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 2, 2, 4)
)
cnpdMIBNotificationsGroup.setObjects(
      *(("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdRisingEvent"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdFallingEvent"))
)
if mibBuilder.loadTexts:
    cnpdMIBNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cnpdMIBNotificationsGroup.setDescription("The set of notification events supported.")


# Agent capabilities


# Module compliance

cnpdMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 244, 2, 1, 1)
)
cnpdMIBCompliance.setObjects(
      *(("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdStatsGroup"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdTopNGroup"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdThresholdGroup"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdMIBNotificationsGroup"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdMIBNotificationsConfigGroup"),
        ("CISCO-NBAR-PROTOCOL-DISCOVERY-MIB", "cnpdSupportedProtocolsGroup"))
)
if mibBuilder.loadTexts:
    cnpdMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cnpdMIBCompliance.setDescription("The compliance statement for entities that implement NBAR Protocol Discovery on a Cisco router.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NBAR-PROTOCOL-DISCOVERY-MIB",
    **{"CiscoPdProtocolIndex": CiscoPdProtocolIndex,
       "CiscoPdProtocolName": CiscoPdProtocolName,
       "CiscoPdDataType": CiscoPdDataType,
       "ciscoNbarProtocolDiscoveryMIB": ciscoNbarProtocolDiscoveryMIB,
       "cnpdMIBNotifications": cnpdMIBNotifications,
       "cnpdThresholdRisingEvent": cnpdThresholdRisingEvent,
       "cnpdThresholdFallingEvent": cnpdThresholdFallingEvent,
       "cnpdMIBObjects": cnpdMIBObjects,
       "cnpdStatus": cnpdStatus,
       "cnpdStatusTable": cnpdStatusTable,
       "cnpdStatusEntry": cnpdStatusEntry,
       "cnpdStatusPdEnable": cnpdStatusPdEnable,
       "cnpdStatusLastUpdateTime": cnpdStatusLastUpdateTime,
       "cnpdAllStats": cnpdAllStats,
       "cnpdAllStatsTable": cnpdAllStatsTable,
       "cnpdAllStatsEntry": cnpdAllStatsEntry,
       "cnpdAllStatsProtocolsIndex": cnpdAllStatsProtocolsIndex,
       "cnpdAllStatsProtocolName": cnpdAllStatsProtocolName,
       "cnpdAllStatsInPkts": cnpdAllStatsInPkts,
       "cnpdAllStatsOutPkts": cnpdAllStatsOutPkts,
       "cnpdAllStatsInBytes": cnpdAllStatsInBytes,
       "cnpdAllStatsOutBytes": cnpdAllStatsOutBytes,
       "cnpdAllStatsHCInPkts": cnpdAllStatsHCInPkts,
       "cnpdAllStatsHCOutPkts": cnpdAllStatsHCOutPkts,
       "cnpdAllStatsHCInBytes": cnpdAllStatsHCInBytes,
       "cnpdAllStatsHCOutBytes": cnpdAllStatsHCOutBytes,
       "cnpdAllStatsInBitRate": cnpdAllStatsInBitRate,
       "cnpdAllStatsOutBitRate": cnpdAllStatsOutBitRate,
       "cnpdTopNConfig": cnpdTopNConfig,
       "cnpdTopNConfigTable": cnpdTopNConfigTable,
       "cnpdTopNConfigEntry": cnpdTopNConfigEntry,
       "cnpdTopNConfigIndex": cnpdTopNConfigIndex,
       "cnpdTopNConfigIfIndex": cnpdTopNConfigIfIndex,
       "cnpdTopNConfigStatsSelect": cnpdTopNConfigStatsSelect,
       "cnpdTopNConfigSampleTime": cnpdTopNConfigSampleTime,
       "cnpdTopNConfigRequestedSize": cnpdTopNConfigRequestedSize,
       "cnpdTopNConfigGrantedSize": cnpdTopNConfigGrantedSize,
       "cnpdTopNConfigTime": cnpdTopNConfigTime,
       "cnpdTopNConfigStatus": cnpdTopNConfigStatus,
       "cnpdTopNStats": cnpdTopNStats,
       "cnpdTopNStatsTable": cnpdTopNStatsTable,
       "cnpdTopNStatsEntry": cnpdTopNStatsEntry,
       "cnpdTopNStatsIndex": cnpdTopNStatsIndex,
       "cnpdTopNStatsProtocolName": cnpdTopNStatsProtocolName,
       "cnpdTopNStatsRate": cnpdTopNStatsRate,
       "cnpdTopNStatsHCRate": cnpdTopNStatsHCRate,
       "cnpdThresholdConfig": cnpdThresholdConfig,
       "cnpdThresholdConfigTable": cnpdThresholdConfigTable,
       "cnpdThresholdConfigEntry": cnpdThresholdConfigEntry,
       "cnpdThresholdConfigIndex": cnpdThresholdConfigIndex,
       "cnpdThresholdConfigIfIndex": cnpdThresholdConfigIfIndex,
       "cnpdThresholdConfigInterval": cnpdThresholdConfigInterval,
       "cnpdThresholdConfigSampleType": cnpdThresholdConfigSampleType,
       "cnpdThresholdConfigProtocol": cnpdThresholdConfigProtocol,
       "cnpdThresholdConfigProtocolAny": cnpdThresholdConfigProtocolAny,
       "cnpdThresholdConfigStatsSelect": cnpdThresholdConfigStatsSelect,
       "cnpdThresholdConfigStartup": cnpdThresholdConfigStartup,
       "cnpdThresholdConfigRising": cnpdThresholdConfigRising,
       "cnpdThresholdConfigFalling": cnpdThresholdConfigFalling,
       "cnpdThresholdConfigStatus": cnpdThresholdConfigStatus,
       "cnpdThresholdHistory": cnpdThresholdHistory,
       "cnpdThresholdHistoryTable": cnpdThresholdHistoryTable,
       "cnpdThresholdHistoryEntry": cnpdThresholdHistoryEntry,
       "cnpdThresholdHistoryIndex": cnpdThresholdHistoryIndex,
       "cnpdThresholdHistoryConfigIndex": cnpdThresholdHistoryConfigIndex,
       "cnpdThresholdHistoryValue": cnpdThresholdHistoryValue,
       "cnpdThresholdHistoryType": cnpdThresholdHistoryType,
       "cnpdThresholdHistoryTime": cnpdThresholdHistoryTime,
       "cnpdThresholdHistoryProtocol": cnpdThresholdHistoryProtocol,
       "cnpdThresholdHistoryStatsSelect": cnpdThresholdHistoryStatsSelect,
       "cnpdNotificationsConfig": cnpdNotificationsConfig,
       "cnpdNotificationsEnable": cnpdNotificationsEnable,
       "cnpdSupportedProtocols": cnpdSupportedProtocols,
       "cnpdSupportedProtocolsTable": cnpdSupportedProtocolsTable,
       "cnpdSupportedProtocolsEntry": cnpdSupportedProtocolsEntry,
       "cnpdSupportedProtocolsIndex": cnpdSupportedProtocolsIndex,
       "cnpdSupportedProtocolsName": cnpdSupportedProtocolsName,
       "cnpdMIBConformance": cnpdMIBConformance,
       "cnpdMIBCompliances": cnpdMIBCompliances,
       "cnpdMIBCompliance": cnpdMIBCompliance,
       "cnpdMIBGroups": cnpdMIBGroups,
       "cnpdStatsGroup": cnpdStatsGroup,
       "cnpdTopNGroup": cnpdTopNGroup,
       "cnpdThresholdGroup": cnpdThresholdGroup,
       "cnpdMIBNotificationsGroup": cnpdMIBNotificationsGroup,
       "cnpdMIBNotificationsConfigGroup": cnpdMIBNotificationsConfigGroup,
       "cnpdSupportedProtocolsGroup": cnpdSupportedProtocolsGroup}
)
