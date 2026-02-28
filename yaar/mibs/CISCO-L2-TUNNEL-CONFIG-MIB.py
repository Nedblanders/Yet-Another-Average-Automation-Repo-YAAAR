# SNMP MIB module (CISCO-L2-TUNNEL-CONFIG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-L2-TUNNEL-CONFIG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:41:38 2026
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

(QosLayer2Cos,) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "QosLayer2Cos")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoL2TunnelConfigMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246)
)
if mibBuilder.loadTexts:
    ciscoL2TunnelConfigMIB.setRevisions(
        ("2007-02-15 00:00",
         "2006-07-25 00:00",
         "2005-06-27 00:00",
         "2004-06-09 00:00",
         "2003-09-03 00:00",
         "2002-05-31 10:00",
         "2002-02-14 00:00")
    )
if mibBuilder.loadTexts:
    ciscoL2TunnelConfigMIB.setLastUpdated("200702150000Z")
if mibBuilder.loadTexts:
    ciscoL2TunnelConfigMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoL2TunnelConfigMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoL2TunnelConfigMIB.setDescription("This MIB module is for layer 2 tunneling related configurations on a device. Tunneling allows separate local networks to be considered as a single VLAN. These separate networks are connected via an ISP, which will tunnel the packets from one network to another, making it appear as if the two networks are actually just one.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CltcMIBObjects_ObjectIdentity = ObjectIdentity
cltcMIBObjects = _CltcMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1)
)
_CltcGlobal_ObjectIdentity = ObjectIdentity
cltcGlobal = _CltcGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 1)
)
_CltcTunnelCos_Type = QosLayer2Cos
_CltcTunnelCos_Object = MibScalar
cltcTunnelCos = _CltcTunnelCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 1, 1),
    _CltcTunnelCos_Type()
)
cltcTunnelCos.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cltcTunnelCos.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelCos.setDescription("Specifies the user priority of the tunneled PDUs and applies to all ingress tunneling interfaces.")
_CltcNotificationEnable_Type = TruthValue
_CltcNotificationEnable_Object = MibScalar
cltcNotificationEnable = _CltcNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 1, 2),
    _CltcNotificationEnable_Type()
)
cltcNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cltcNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    cltcNotificationEnable.setDescription("This object indicates whether the system will generate the cltcTunnelDropThresholdExceeded and cltcTunnelShutdownThresholdExceeded notifications.")
_CltcTunnelSysDropThreshold_Type = Unsigned32
_CltcTunnelSysDropThreshold_Object = MibScalar
cltcTunnelSysDropThreshold = _CltcTunnelSysDropThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 1, 3),
    _CltcTunnelSysDropThreshold_Type()
)
cltcTunnelSysDropThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cltcTunnelSysDropThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelSysDropThreshold.setUnits("PDUs/sec")
if mibBuilder.loadTexts:
    cltcTunnelSysDropThreshold.setDescription("This object specifies the drop threshold at the system level. A value of zero indicates that system level rate limiting is disabled.")
_CltcTunnelSysDropNotifEnable_Type = TruthValue
_CltcTunnelSysDropNotifEnable_Object = MibScalar
cltcTunnelSysDropNotifEnable = _CltcTunnelSysDropNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 1, 4),
    _CltcTunnelSysDropNotifEnable_Type()
)
cltcTunnelSysDropNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cltcTunnelSysDropNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelSysDropNotifEnable.setDescription("This object specifies whether the system will generate the cltcTunnelSysDropThresholdExceeded notification.")
_CltcDot1qTunnel_ObjectIdentity = ObjectIdentity
cltcDot1qTunnel = _CltcDot1qTunnel_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 2)
)
_CltcDot1qTunnelTable_Object = MibTable
cltcDot1qTunnelTable = _CltcDot1qTunnelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cltcDot1qTunnelTable.setStatus("current")
if mibBuilder.loadTexts:
    cltcDot1qTunnelTable.setDescription("This table contains information about the dot1q tunnel interfaces. Only dot1q tunneling capable interfaces are shown. 1Q-in-1Q will allow service providers to separate the traffic of various customers within their infrastructure while the customers appear to be on the same VLANs.")
_CltcDot1qTunnelEntry_Object = MibTableRow
cltcDot1qTunnelEntry = _CltcDot1qTunnelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 2, 1, 1)
)
cltcDot1qTunnelEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cltcDot1qTunnelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cltcDot1qTunnelEntry.setDescription("Information about the dot1q tunnel. Only dot1q tunneling capable interfaces are shown.")


class _CltcDot1qTunnelMode_Type(Integer32):
    """Custom type cltcDot1qTunnelMode based on Integer32"""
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


_CltcDot1qTunnelMode_Type.__name__ = "Integer32"
_CltcDot1qTunnelMode_Object = MibTableColumn
cltcDot1qTunnelMode = _CltcDot1qTunnelMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 2, 1, 1, 1),
    _CltcDot1qTunnelMode_Type()
)
cltcDot1qTunnelMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cltcDot1qTunnelMode.setStatus("current")
if mibBuilder.loadTexts:
    cltcDot1qTunnelMode.setDescription("Indicates the dot1q tunnel mode of the interface. Setting the interface to dot1q tunnel 'disabled' mode causes the dot1q tunnel feature to be disabled on this interface. Setting the interface to dot1q tunnel 'enabled' mode causes the dot1q tunnel feature to be enabled on this interface.")
_CltcTunneledProtocol_ObjectIdentity = ObjectIdentity
cltcTunneledProtocol = _CltcTunneledProtocol_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 3)
)
_CltcTunneledProtocolTable_Object = MibTable
cltcTunneledProtocolTable = _CltcTunneledProtocolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cltcTunneledProtocolTable.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunneledProtocolTable.setDescription("This table contains information about the protocols being tunneled. Only tunneled protocol filtering capable interfaces are shown.")
_CltcTunneledProtocolEntry_Object = MibTableRow
cltcTunneledProtocolEntry = _CltcTunneledProtocolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 3, 1, 1)
)
cltcTunneledProtocolEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cltcTunneledProtocolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunneledProtocolEntry.setDescription("Information about the protocols being tunneled. Only tunneled protocol filtering capable interfaces are shown.")


class _CltcTunneledProtocolType_Type(Bits):
    """Custom type cltcTunneledProtocolType based on Bits"""
    namedValues = NamedValues(
        *(("cdp", 0),
          ("vtp", 1),
          ("stp", 2),
          ("eoam", 3),
          ("lldp", 4))
    )

_CltcTunneledProtocolType_Type.__name__ = "Bits"
_CltcTunneledProtocolType_Object = MibTableColumn
cltcTunneledProtocolType = _CltcTunneledProtocolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 3, 1, 1, 1),
    _CltcTunneledProtocolType_Type()
)
cltcTunneledProtocolType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cltcTunneledProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunneledProtocolType.setDescription("Indicates tunneled protocol of the interface. If a BIT is set, then the value of the corresponding protocol is tunneled. Specifically, if the 'cdp(0)' BIT is set, then the Cisco Discovery Protocol PDU is tunneled; if the 'vtp(1)' BIT is set, then the VLAN Trunking Protocol PDU is tunneled; if the 'stp(2)' BIT is set, then the Spanning Tree Protocol PDU is tunneled; if the 'eoam(3)' BIT is set, then the ethernet Operation, Administration and Maintenance PDU is tunneled; if the 'lldp(4)' BIT is set, then the Link Layer Discovery Protocol is tunneled. If the bit for a given protocol is set for an interface, then the statistics for that interface and protocol will start to be monitored.")
_CltcTunnelThreshold_ObjectIdentity = ObjectIdentity
cltcTunnelThreshold = _CltcTunnelThreshold_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 4)
)
_CltcTunnelThresholdTable_Object = MibTable
cltcTunnelThresholdTable = _CltcTunnelThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cltcTunnelThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelThresholdTable.setDescription("This table contains information about the thresholds for protocol tunneling. Only tunneled protocol filtering capable interfaces are shown. The objects will be on a per interface, per protocol basis.")
_CltcTunnelThresholdEntry_Object = MibTableRow
cltcTunnelThresholdEntry = _CltcTunnelThresholdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 4, 1, 1)
)
cltcTunnelThresholdEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelThresholdProtocolIndex"),
)
if mibBuilder.loadTexts:
    cltcTunnelThresholdEntry.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelThresholdEntry.setDescription("Information about the thresholds for protocol tunneling. Only tunneled protocol filtering capable interfaces are shown. The entries will be on a per interface, per protocol basis")


class _CltcTunnelThresholdProtocolIndex_Type(Integer32):
    """Custom type cltcTunnelThresholdProtocolIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("all", 1),
          ("cdp", 2),
          ("vtp", 3),
          ("stp", 4),
          ("eoam", 5),
          ("lldp", 6))
    )


_CltcTunnelThresholdProtocolIndex_Type.__name__ = "Integer32"
_CltcTunnelThresholdProtocolIndex_Object = MibTableColumn
cltcTunnelThresholdProtocolIndex = _CltcTunnelThresholdProtocolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 4, 1, 1, 1),
    _CltcTunnelThresholdProtocolIndex_Type()
)
cltcTunnelThresholdProtocolIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cltcTunnelThresholdProtocolIndex.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelThresholdProtocolIndex.setDescription("A tunneled protocol of an interface. - all(1) is supported for devices which allow the setting of thresholds on a per interface basis. This threshold is a combined threshold for the interface which includes all supported protocols. - cdp(2), vtp(3), stp(4), eoam(5) and lldp(6) are supported for devices which allow the setting of thresholds on a per interface, per protocol basis.")


class _CltcTunnelDropThreshold_Type(Unsigned32):
    """Custom type cltcTunnelDropThreshold based on Unsigned32"""
    defaultValue = 0


_CltcTunnelDropThreshold_Type.__name__ = "Unsigned32"
_CltcTunnelDropThreshold_Object = MibTableColumn
cltcTunnelDropThreshold = _CltcTunnelDropThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 4, 1, 1, 2),
    _CltcTunnelDropThreshold_Type()
)
cltcTunnelDropThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cltcTunnelDropThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelDropThreshold.setUnits("PDUs/sec")
if mibBuilder.loadTexts:
    cltcTunnelDropThreshold.setDescription("The drop threshold on an interface for a given protocol. After reaching this drop threshold, the interface will start dropping PDUs for the given protocol. This value cannot be greater than the value of cltcTunnelShutdownThreshold. A value of 0 indicates that no limit is set.")


class _CltcTunnelShutdownThreshold_Type(Unsigned32):
    """Custom type cltcTunnelShutdownThreshold based on Unsigned32"""
    defaultValue = 0


_CltcTunnelShutdownThreshold_Type.__name__ = "Unsigned32"
_CltcTunnelShutdownThreshold_Object = MibTableColumn
cltcTunnelShutdownThreshold = _CltcTunnelShutdownThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 4, 1, 1, 3),
    _CltcTunnelShutdownThreshold_Type()
)
cltcTunnelShutdownThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cltcTunnelShutdownThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelShutdownThreshold.setUnits("PDUs/sec")
if mibBuilder.loadTexts:
    cltcTunnelShutdownThreshold.setDescription("The shutdown threshold on an interface for a given protocol. After reaching the shutdown threshold, the interface will shutdown for the given protocol. This value cannot be less than the value of cltcTunnelDropThreshold. A value of 0 indicates that no limit is set.")
_CltcTunnelStatistics_ObjectIdentity = ObjectIdentity
cltcTunnelStatistics = _CltcTunnelStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 5)
)
_CltcTunnelStatisticsTable_Object = MibTable
cltcTunnelStatisticsTable = _CltcTunnelStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cltcTunnelStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelStatisticsTable.setDescription("This table contains protocol tunneling statistics on the interface.")
_CltcTunnelStatisticsEntry_Object = MibTableRow
cltcTunnelStatisticsEntry = _CltcTunnelStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 5, 1, 1)
)
cltcTunnelStatisticsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunneledProtocolIndex"),
)
if mibBuilder.loadTexts:
    cltcTunnelStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelStatisticsEntry.setDescription("Protocol tunneling statistics on the interface.")


class _CltcTunneledProtocolIndex_Type(Integer32):
    """Custom type cltcTunneledProtocolIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("cdp", 2),
          ("vtp", 3),
          ("stp", 4),
          ("eoam", 5),
          ("lldp", 6))
    )


_CltcTunneledProtocolIndex_Type.__name__ = "Integer32"
_CltcTunneledProtocolIndex_Object = MibTableColumn
cltcTunneledProtocolIndex = _CltcTunneledProtocolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 5, 1, 1, 1),
    _CltcTunneledProtocolIndex_Type()
)
cltcTunneledProtocolIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cltcTunneledProtocolIndex.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunneledProtocolIndex.setDescription("A tunneled protocol of an interface.")
_CltcTunnelEncapStats_Type = Counter32
_CltcTunnelEncapStats_Object = MibTableColumn
cltcTunnelEncapStats = _CltcTunnelEncapStats_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 5, 1, 1, 2),
    _CltcTunnelEncapStats_Type()
)
cltcTunnelEncapStats.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cltcTunnelEncapStats.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelEncapStats.setUnits("encapsulated PDUs")
if mibBuilder.loadTexts:
    cltcTunnelEncapStats.setDescription("The tunneled PDU encapsulation statistics of an interface. These statistics cover the number of tunneled ingress PDUs.")
_CltcTunnelDeEncapStats_Type = Counter32
_CltcTunnelDeEncapStats_Object = MibTableColumn
cltcTunnelDeEncapStats = _CltcTunnelDeEncapStats_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 5, 1, 1, 3),
    _CltcTunnelDeEncapStats_Type()
)
cltcTunnelDeEncapStats.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cltcTunnelDeEncapStats.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelDeEncapStats.setUnits("de-encapsulated PDUs")
if mibBuilder.loadTexts:
    cltcTunnelDeEncapStats.setDescription("The tunneled PDU de-encapsulation statistics of an interface. These statistics cover the number of tunneled egress PDUs.")
_CltcTunnelDropStats_Type = Counter32
_CltcTunnelDropStats_Object = MibTableColumn
cltcTunnelDropStats = _CltcTunnelDropStats_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 5, 1, 1, 4),
    _CltcTunnelDropStats_Type()
)
cltcTunnelDropStats.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cltcTunnelDropStats.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelDropStats.setUnits("PDUs")
if mibBuilder.loadTexts:
    cltcTunnelDropStats.setDescription("The number of PDUs dropped on an interface for a given protocol. The PDUs will be dropped when the cltcTunnelDropThreshold is reached.")
_CltcTunnelDropStatTable_Object = MibTable
cltcTunnelDropStatTable = _CltcTunnelDropStatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cltcTunnelDropStatTable.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelDropStatTable.setDescription("This table contains protocol tunneling drop statistics.")
_CltcTunnelDropStatEntry_Object = MibTableRow
cltcTunnelDropStatEntry = _CltcTunnelDropStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 5, 2, 1)
)
cltcTunnelDropStatEntry.setIndexNames(
    (0, "CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunneledProtocolIndex"),
)
if mibBuilder.loadTexts:
    cltcTunnelDropStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelDropStatEntry.setDescription("Drop statistics for a tunneled protocol.")
_CltcTunnelTotalDropStats_Type = Counter32
_CltcTunnelTotalDropStats_Object = MibTableColumn
cltcTunnelTotalDropStats = _CltcTunnelTotalDropStats_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 5, 2, 1, 1),
    _CltcTunnelTotalDropStats_Type()
)
cltcTunnelTotalDropStats.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cltcTunnelTotalDropStats.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelTotalDropStats.setUnits("encapsulated PDUs")
if mibBuilder.loadTexts:
    cltcTunnelTotalDropStats.setDescription("The number of tunneled ingress PDUs that have been dropped.")
_CltcDot1qAllTagged_ObjectIdentity = ObjectIdentity
cltcDot1qAllTagged = _CltcDot1qAllTagged_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 6)
)
_CltcDot1qAllTaggedEnabled_Type = TruthValue
_CltcDot1qAllTaggedEnabled_Object = MibScalar
cltcDot1qAllTaggedEnabled = _CltcDot1qAllTaggedEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 6, 1),
    _CltcDot1qAllTaggedEnabled_Type()
)
cltcDot1qAllTaggedEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cltcDot1qAllTaggedEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cltcDot1qAllTaggedEnabled.setDescription("This object controls if dot1q-all-tagged feature is enabled in the managed system.")
_CltcDot1qAllTaggedIfTable_Object = MibTable
cltcDot1qAllTaggedIfTable = _CltcDot1qAllTaggedIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 6, 2)
)
if mibBuilder.loadTexts:
    cltcDot1qAllTaggedIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cltcDot1qAllTaggedIfTable.setDescription("This table contains information about the dot1q-all-tagged feature's configuration of capable interfaces in the system.")
_CltcDot1qAllTaggedIfEntry_Object = MibTableRow
cltcDot1qAllTaggedIfEntry = _CltcDot1qAllTaggedIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 6, 2, 1)
)
cltcDot1qAllTaggedIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cltcDot1qAllTaggedIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cltcDot1qAllTaggedIfEntry.setDescription("Configuration of dot1q-all-tagged feature on interfaces. Each entry is created for a dot1q-all-tagged capable interface in the system.")
_CltcDot1qAllTaggedIfEnabled_Type = TruthValue
_CltcDot1qAllTaggedIfEnabled_Object = MibTableColumn
cltcDot1qAllTaggedIfEnabled = _CltcDot1qAllTaggedIfEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 1, 6, 2, 1, 1),
    _CltcDot1qAllTaggedIfEnabled_Type()
)
cltcDot1qAllTaggedIfEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cltcDot1qAllTaggedIfEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cltcDot1qAllTaggedIfEnabled.setDescription("This object specifies whether dot1q-all-tagged feature has been enabled on a specific interface.")
_CltcMIBNotifications_ObjectIdentity = ObjectIdentity
cltcMIBNotifications = _CltcMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 2)
)
_CltcMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
cltcMIBNotificationsPrefix = _CltcMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 2, 0)
)
_CltcMIBConformance_ObjectIdentity = ObjectIdentity
cltcMIBConformance = _CltcMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3)
)
_CltcMIBCompliances_ObjectIdentity = ObjectIdentity
cltcMIBCompliances = _CltcMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 1)
)
_CltcMIBGroups_ObjectIdentity = ObjectIdentity
cltcMIBGroups = _CltcMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2)
)

# Managed Objects groups

cltcDot1qTunnelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2, 1)
)
cltcDot1qTunnelGroup.setObjects(
    ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcDot1qTunnelMode")
)
if mibBuilder.loadTexts:
    cltcDot1qTunnelGroup.setStatus("current")
if mibBuilder.loadTexts:
    cltcDot1qTunnelGroup.setDescription("A collection of objects for configuring dot1q tunnneling.")

cltcTunneledProtocolGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2, 2)
)
cltcTunneledProtocolGroup.setObjects(
      *(("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunneledProtocolType"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelCos"))
)
if mibBuilder.loadTexts:
    cltcTunneledProtocolGroup.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunneledProtocolGroup.setDescription("A collection of objects for configuring tunneled protocols.")

cltcTunnelThresholdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2, 3)
)
cltcTunnelThresholdGroup.setObjects(
      *(("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelDropThreshold"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelShutdownThreshold"))
)
if mibBuilder.loadTexts:
    cltcTunnelThresholdGroup.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelThresholdGroup.setDescription("A collection of objects for configuring the thresholds for protocol tunneling.")

cltcTunnelStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2, 4)
)
cltcTunnelStatisticsGroup.setObjects(
      *(("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelEncapStats"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelDeEncapStats"))
)
if mibBuilder.loadTexts:
    cltcTunnelStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelStatisticsGroup.setDescription("A collection of objects which give the statistics regarding the tunneling interfaces.")

cltcDot1qAllTaggedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2, 5)
)
cltcDot1qAllTaggedGroup.setObjects(
      *(("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcDot1qAllTaggedEnabled"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcDot1qAllTaggedIfEnabled"))
)
if mibBuilder.loadTexts:
    cltcDot1qAllTaggedGroup.setStatus("current")
if mibBuilder.loadTexts:
    cltcDot1qAllTaggedGroup.setDescription("A collection of objects for configuring the dot1q-all-tagged feature in the system.")

cltcTunnelDropStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2, 6)
)
cltcTunnelDropStatisticsGroup.setObjects(
    ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelDropStats")
)
if mibBuilder.loadTexts:
    cltcTunnelDropStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelDropStatisticsGroup.setDescription("A collection of objects which give the statistics regarding dropped PDUs on the tunneling interfaces.")

cltcNotifsEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2, 7)
)
cltcNotifsEnableGroup.setObjects(
    ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcNotificationEnable")
)
if mibBuilder.loadTexts:
    cltcNotifsEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cltcNotifsEnableGroup.setDescription("A collections of objects used to enable notifications.")

cltcTunnelTotalDropGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2, 9)
)
cltcTunnelTotalDropGroup.setObjects(
    ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelTotalDropStats")
)
if mibBuilder.loadTexts:
    cltcTunnelTotalDropGroup.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelTotalDropGroup.setDescription("A collection of objects which give the statistics regarding total number of dropped PDUs per protocol type.")

cltcTunnelSysDropNotifEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2, 10)
)
cltcTunnelSysDropNotifEnableGroup.setObjects(
    ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelSysDropNotifEnable")
)
if mibBuilder.loadTexts:
    cltcTunnelSysDropNotifEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelSysDropNotifEnableGroup.setDescription("A collection of object to enable cltcTunnelSysDropThresholdExceeded notification.")

cltcTunnelSysDropGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2, 11)
)
cltcTunnelSysDropGroup.setObjects(
    ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelSysDropThreshold")
)
if mibBuilder.loadTexts:
    cltcTunnelSysDropGroup.setStatus("current")
if mibBuilder.loadTexts:
    cltcTunnelSysDropGroup.setDescription("A collection of object for configuring the system level rate limiting.")


# Notification objects

cltcTunnelDropThresholdExceeded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 2, 0, 1)
)
cltcTunnelDropThresholdExceeded.setObjects(
    ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelDropThreshold")
)
if mibBuilder.loadTexts:
    cltcTunnelDropThresholdExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cltcTunnelDropThresholdExceeded.setDescription("This notification is generated when the cltcTunnelDropThreshold has been exceeded.")

cltcTunnelShutdownThresholdExceeded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 2, 0, 2)
)
cltcTunnelShutdownThresholdExceeded.setObjects(
    ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelShutdownThreshold")
)
if mibBuilder.loadTexts:
    cltcTunnelShutdownThresholdExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cltcTunnelShutdownThresholdExceeded.setDescription("This notification is generated when the cltcTunnelShutdownThreshold has been exceeded.")

cltcTunnelSysDropThresholdExceeded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 2, 0, 3)
)
cltcTunnelSysDropThresholdExceeded.setObjects(
    ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelSysDropThreshold")
)
if mibBuilder.loadTexts:
    cltcTunnelSysDropThresholdExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cltcTunnelSysDropThresholdExceeded.setDescription("This notification is generated when the cltcTunnelSysDropThreshold has been exceeded.")


# Notifications groups

cltcTunnelThresholdNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2, 8)
)
cltcTunnelThresholdNotifsGroup.setObjects(
      *(("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelDropThresholdExceeded"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelShutdownThresholdExceeded"))
)
if mibBuilder.loadTexts:
    cltcTunnelThresholdNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cltcTunnelThresholdNotifsGroup.setDescription("A collection of notifications used for the tunnel thresholds.")

cltcTunnelSysDropNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 2, 12)
)
cltcTunnelSysDropNotifGroup.setObjects(
    ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelSysDropThresholdExceeded")
)
if mibBuilder.loadTexts:
    cltcTunnelSysDropNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cltcTunnelSysDropNotifGroup.setDescription("A collection of notification used for the system level rate limiting has been exceeded.")


# Agent capabilities


# Module compliance

cltcMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 1, 1)
)
cltcMIBCompliance.setObjects(
      *(("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcDot1qTunnelGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunneledProtocolGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelThresholdGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelStatisticsGroup"))
)
if mibBuilder.loadTexts:
    cltcMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cltcMIBCompliance.setDescription("The compliance statement for the CISCO-L2-TUNNEL-CONFIG-MIB.")

cltcMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 1, 2)
)
cltcMIBCompliance2.setObjects(
      *(("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcDot1qTunnelGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunneledProtocolGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelThresholdGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelStatisticsGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcDot1qAllTaggedGroup"))
)
if mibBuilder.loadTexts:
    cltcMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cltcMIBCompliance2.setDescription("The compliance statement for the CISCO-L2-TUNNEL-CONFIG-MIB.")

cltcMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 1, 3)
)
cltcMIBCompliance3.setObjects(
      *(("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcDot1qTunnelGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunneledProtocolGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelThresholdGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelStatisticsGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcDot1qAllTaggedGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelDropStatisticsGroup"))
)
if mibBuilder.loadTexts:
    cltcMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cltcMIBCompliance3.setDescription("The compliance statement for the CISCO-L2-TUNNEL-CONFIG-MIB.")

cltcMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 1, 4)
)
cltcMIBCompliance4.setObjects(
      *(("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcDot1qTunnelGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunneledProtocolGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelThresholdGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelStatisticsGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcDot1qAllTaggedGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelDropStatisticsGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcNotifsEnableGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelThresholdNotifsGroup"))
)
if mibBuilder.loadTexts:
    cltcMIBCompliance4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cltcMIBCompliance4.setDescription("The compliance statement for the CISCO-L2-TUNNEL-CONFIG-MIB.")

cltcMIBCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 246, 3, 1, 5)
)
cltcMIBCompliance5.setObjects(
      *(("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcDot1qTunnelGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunneledProtocolGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelThresholdGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelStatisticsGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcDot1qAllTaggedGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelDropStatisticsGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelTotalDropGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcNotifsEnableGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelThresholdNotifsGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelSysDropNotifEnableGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelSysDropGroup"),
        ("CISCO-L2-TUNNEL-CONFIG-MIB", "cltcTunnelSysDropNotifGroup"))
)
if mibBuilder.loadTexts:
    cltcMIBCompliance5.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cltcMIBCompliance5.setDescription("The compliance statement for the CISCO-L2-TUNNEL-CONFIG-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-L2-TUNNEL-CONFIG-MIB",
    **{"ciscoL2TunnelConfigMIB": ciscoL2TunnelConfigMIB,
       "cltcMIBObjects": cltcMIBObjects,
       "cltcGlobal": cltcGlobal,
       "cltcTunnelCos": cltcTunnelCos,
       "cltcNotificationEnable": cltcNotificationEnable,
       "cltcTunnelSysDropThreshold": cltcTunnelSysDropThreshold,
       "cltcTunnelSysDropNotifEnable": cltcTunnelSysDropNotifEnable,
       "cltcDot1qTunnel": cltcDot1qTunnel,
       "cltcDot1qTunnelTable": cltcDot1qTunnelTable,
       "cltcDot1qTunnelEntry": cltcDot1qTunnelEntry,
       "cltcDot1qTunnelMode": cltcDot1qTunnelMode,
       "cltcTunneledProtocol": cltcTunneledProtocol,
       "cltcTunneledProtocolTable": cltcTunneledProtocolTable,
       "cltcTunneledProtocolEntry": cltcTunneledProtocolEntry,
       "cltcTunneledProtocolType": cltcTunneledProtocolType,
       "cltcTunnelThreshold": cltcTunnelThreshold,
       "cltcTunnelThresholdTable": cltcTunnelThresholdTable,
       "cltcTunnelThresholdEntry": cltcTunnelThresholdEntry,
       "cltcTunnelThresholdProtocolIndex": cltcTunnelThresholdProtocolIndex,
       "cltcTunnelDropThreshold": cltcTunnelDropThreshold,
       "cltcTunnelShutdownThreshold": cltcTunnelShutdownThreshold,
       "cltcTunnelStatistics": cltcTunnelStatistics,
       "cltcTunnelStatisticsTable": cltcTunnelStatisticsTable,
       "cltcTunnelStatisticsEntry": cltcTunnelStatisticsEntry,
       "cltcTunneledProtocolIndex": cltcTunneledProtocolIndex,
       "cltcTunnelEncapStats": cltcTunnelEncapStats,
       "cltcTunnelDeEncapStats": cltcTunnelDeEncapStats,
       "cltcTunnelDropStats": cltcTunnelDropStats,
       "cltcTunnelDropStatTable": cltcTunnelDropStatTable,
       "cltcTunnelDropStatEntry": cltcTunnelDropStatEntry,
       "cltcTunnelTotalDropStats": cltcTunnelTotalDropStats,
       "cltcDot1qAllTagged": cltcDot1qAllTagged,
       "cltcDot1qAllTaggedEnabled": cltcDot1qAllTaggedEnabled,
       "cltcDot1qAllTaggedIfTable": cltcDot1qAllTaggedIfTable,
       "cltcDot1qAllTaggedIfEntry": cltcDot1qAllTaggedIfEntry,
       "cltcDot1qAllTaggedIfEnabled": cltcDot1qAllTaggedIfEnabled,
       "cltcMIBNotifications": cltcMIBNotifications,
       "cltcMIBNotificationsPrefix": cltcMIBNotificationsPrefix,
       "cltcTunnelDropThresholdExceeded": cltcTunnelDropThresholdExceeded,
       "cltcTunnelShutdownThresholdExceeded": cltcTunnelShutdownThresholdExceeded,
       "cltcTunnelSysDropThresholdExceeded": cltcTunnelSysDropThresholdExceeded,
       "cltcMIBConformance": cltcMIBConformance,
       "cltcMIBCompliances": cltcMIBCompliances,
       "cltcMIBCompliance": cltcMIBCompliance,
       "cltcMIBCompliance2": cltcMIBCompliance2,
       "cltcMIBCompliance3": cltcMIBCompliance3,
       "cltcMIBCompliance4": cltcMIBCompliance4,
       "cltcMIBCompliance5": cltcMIBCompliance5,
       "cltcMIBGroups": cltcMIBGroups,
       "cltcDot1qTunnelGroup": cltcDot1qTunnelGroup,
       "cltcTunneledProtocolGroup": cltcTunneledProtocolGroup,
       "cltcTunnelThresholdGroup": cltcTunnelThresholdGroup,
       "cltcTunnelStatisticsGroup": cltcTunnelStatisticsGroup,
       "cltcDot1qAllTaggedGroup": cltcDot1qAllTaggedGroup,
       "cltcTunnelDropStatisticsGroup": cltcTunnelDropStatisticsGroup,
       "cltcNotifsEnableGroup": cltcNotifsEnableGroup,
       "cltcTunnelThresholdNotifsGroup": cltcTunnelThresholdNotifsGroup,
       "cltcTunnelTotalDropGroup": cltcTunnelTotalDropGroup,
       "cltcTunnelSysDropNotifEnableGroup": cltcTunnelSysDropNotifEnableGroup,
       "cltcTunnelSysDropGroup": cltcTunnelSysDropGroup,
       "cltcTunnelSysDropNotifGroup": cltcTunnelSysDropNotifGroup}
)
