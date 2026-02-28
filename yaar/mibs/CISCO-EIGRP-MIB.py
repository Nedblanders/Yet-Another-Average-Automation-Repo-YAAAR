# SNMP MIB module (CISCO-EIGRP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-EIGRP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:14:20 2026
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

(InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifIndex")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

ciscoEigrpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 449)
)
if mibBuilder.loadTexts:
    ciscoEigrpMIB.setRevisions(
        ("2011-11-24 00:00",
         "2004-11-16 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEigrpMIB.setLastUpdated("201111240000Z")
if mibBuilder.loadTexts:
    ciscoEigrpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEigrpMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-eigrp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEigrpMIB.setDescription("Enhanced Interior Gateway Protocol (EIGRP) is a Cisco proprietary distance vector routing protocol. It is based on the Diffusing Update Algorithm (DUAL), which is a method of finding loop-free paths through a network. Directly connected routers running EIGRP form neighbor adjacencies in order to propagate best-path and alternate-path routing information for configured and learned routes. The tables defined within the MIB are closely aligned with how the router command-line interface for EIGRP displays information on EIGRP configurations, i.e., the topology table contains objects associated with the EIGRP topology commands, and the peer table contains objects associated withe EIGRP neighbor commands, etc. There are five main tables within this mib: EIGRP VPN table Contains information regarding which virtual private networks (VPN) are configured with EIGRP. EIGRP traffic statistics table Contains counter & statistcs regarding specific types of EIGRP packets sent and related collective information per VPN and per autonomous system (AS). EIGRP topology table Contains information regarding EIGRP routes received in updates and originated locally. EIGRP sends and receives routing updates from adjacent routers running EIGRP with which it formed a peer relationship. EIGRP peer (neighbor) table Contains information about neighbor EIGRP routers with which peer adjacencies have been established. EIGRP uses a Hello protocol to form neighbor relationships with directly connected routers also running EIGRP. EIGRP interfaces table Contains information and statistics on each of the configured to run. RIB-scale ========== The Wide-Metrics feature calculates all metrics in 64-bit under named mode EIGRP. Since the RIB can only hold 32-bit, we divide the wide metrics by RIB-scale (range 1-255, default value 128) to convert it to a 32-bit value before assiging it to RIB metrics.")


# Types definitions


# TEXTUAL-CONVENTIONS



class EigrpUpTimeString(TextualConvention, OctetString):
    status = "current"
    displayHint = "8a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 8),
    )

    if mibBuilder.loadTexts:
        description = "Specifies a timer value in days, hours, minutes, and seconds in ASCII format. If the up time is less than 24 hours, the number of days will not be reflected and the string will be formatted like this: 'hh:mm:ss', reflecting hours, minutes, and seconds. If the up time is greater than 24 hours, EIGRP is less precise and the minutes and seconds are not reflected. Instead only the days and hours are shown and the string will be formatted like this: 'xxxdxxh'."


class EigrpVersionString(TextualConvention, OctetString):
    status = "current"
    displayHint = "1d.1d/1d.1d"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 9),
    )

    if mibBuilder.loadTexts:
        description = "Specifies an ASCII string representing the IOS major and minor version followed by the EIGRP major and minor version."


# MIB Managed Objects in the order of their OIDs

_CEigrpMIBNotifications_ObjectIdentity = ObjectIdentity
cEigrpMIBNotifications = _CEigrpMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 0)
)
_CEigrpMIBObjects_ObjectIdentity = ObjectIdentity
cEigrpMIBObjects = _CEigrpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1)
)
_CEigrpVpnInfo_ObjectIdentity = ObjectIdentity
cEigrpVpnInfo = _CEigrpVpnInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 1)
)
_CEigrpVpnTable_Object = MibTable
cEigrpVpnTable = _CEigrpVpnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cEigrpVpnTable.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpVpnTable.setDescription("This table contains information on those VPN's configured to run EIGRP. The VPN creation on a router is independent of the routing protocol to be used over it. A VPN is given a name and has a dedicated routing table associated with it. This routing table is identified internally by a unique integer value.")
_CEigrpVpnEntry_Object = MibTableRow
cEigrpVpnEntry = _CEigrpVpnEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 1, 1, 1)
)
cEigrpVpnEntry.setIndexNames(
    (0, "CISCO-EIGRP-MIB", "cEigrpVpnId"),
)
if mibBuilder.loadTexts:
    cEigrpVpnEntry.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpVpnEntry.setDescription("Information relating to a single VPN which is configured to run EIGRP.")
_CEigrpVpnId_Type = Unsigned32
_CEigrpVpnId_Object = MibTableColumn
cEigrpVpnId = _CEigrpVpnId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 1, 1, 1, 1),
    _CEigrpVpnId_Type()
)
cEigrpVpnId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cEigrpVpnId.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpVpnId.setDescription("The unique VPN identifier. This is a unique integer relative to all other VPN's defined on the router. It also identifies internally the routing table instance.")
_CEigrpVpnName_Type = SnmpAdminString
_CEigrpVpnName_Object = MibTableColumn
cEigrpVpnName = _CEigrpVpnName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 1, 1, 1, 2),
    _CEigrpVpnName_Type()
)
cEigrpVpnName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpVpnName.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpVpnName.setDescription("The name given to the VPN.")
_CEigrpAsInfo_ObjectIdentity = ObjectIdentity
cEigrpAsInfo = _CEigrpAsInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2)
)
_CEigrpTraffStatsTable_Object = MibTable
cEigrpTraffStatsTable = _CEigrpTraffStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cEigrpTraffStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpTraffStatsTable.setDescription("Table of EIGRP traffic statistics and information associated with all EIGRP autonomous systems.")
_CEigrpTraffStatsEntry_Object = MibTableRow
cEigrpTraffStatsEntry = _CEigrpTraffStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1)
)
cEigrpTraffStatsEntry.setIndexNames(
    (0, "CISCO-EIGRP-MIB", "cEigrpVpnId"),
    (0, "CISCO-EIGRP-MIB", "cEigrpAsNumber"),
)
if mibBuilder.loadTexts:
    cEigrpTraffStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpTraffStatsEntry.setDescription("The set of statistics and information for a single EIGRP Autonomous System.")
_CEigrpAsNumber_Type = Unsigned32
_CEigrpAsNumber_Object = MibTableColumn
cEigrpAsNumber = _CEigrpAsNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 1),
    _CEigrpAsNumber_Type()
)
cEigrpAsNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cEigrpAsNumber.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpAsNumber.setDescription("The Autonomous System number which is unique integer per VPN.")
_CEigrpNbrCount_Type = Unsigned32
_CEigrpNbrCount_Object = MibTableColumn
cEigrpNbrCount = _CEigrpNbrCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 2),
    _CEigrpNbrCount_Type()
)
cEigrpNbrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpNbrCount.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpNbrCount.setDescription("The total number of live EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured in the EIGRP AS.")
_CEigrpHellosSent_Type = Counter32
_CEigrpHellosSent_Object = MibTableColumn
cEigrpHellosSent = _CEigrpHellosSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 3),
    _CEigrpHellosSent_Type()
)
cEigrpHellosSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpHellosSent.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpHellosSent.setDescription("The total number Hello packets that have been sent to all EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured for the EIGRP AS.")
_CEigrpHellosRcvd_Type = Counter32
_CEigrpHellosRcvd_Object = MibTableColumn
cEigrpHellosRcvd = _CEigrpHellosRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 4),
    _CEigrpHellosRcvd_Type()
)
cEigrpHellosRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpHellosRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpHellosRcvd.setDescription("The total number Hello packets that have been received from all EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured for the EIGRP AS.")
_CEigrpUpdatesSent_Type = Counter32
_CEigrpUpdatesSent_Object = MibTableColumn
cEigrpUpdatesSent = _CEigrpUpdatesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 5),
    _CEigrpUpdatesSent_Type()
)
cEigrpUpdatesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpUpdatesSent.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpUpdatesSent.setDescription("The total number routing update packets that have been sent to all EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured for the EIGRP AS.")
_CEigrpUpdatesRcvd_Type = Counter32
_CEigrpUpdatesRcvd_Object = MibTableColumn
cEigrpUpdatesRcvd = _CEigrpUpdatesRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 6),
    _CEigrpUpdatesRcvd_Type()
)
cEigrpUpdatesRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpUpdatesRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpUpdatesRcvd.setDescription("The total number routing update packets that have been received from all EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured for the EIGRP AS.")
_CEigrpQueriesSent_Type = Counter32
_CEigrpQueriesSent_Object = MibTableColumn
cEigrpQueriesSent = _CEigrpQueriesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 7),
    _CEigrpQueriesSent_Type()
)
cEigrpQueriesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpQueriesSent.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpQueriesSent.setDescription("The total number alternate route query packets that have been sent to all EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured for the EIGRP AS.")
_CEigrpQueriesRcvd_Type = Counter32
_CEigrpQueriesRcvd_Object = MibTableColumn
cEigrpQueriesRcvd = _CEigrpQueriesRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 8),
    _CEigrpQueriesRcvd_Type()
)
cEigrpQueriesRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpQueriesRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpQueriesRcvd.setDescription("The total number alternate route query packets that have been received from all EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured for the EIGRP AS.")
_CEigrpRepliesSent_Type = Counter32
_CEigrpRepliesSent_Object = MibTableColumn
cEigrpRepliesSent = _CEigrpRepliesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 9),
    _CEigrpRepliesSent_Type()
)
cEigrpRepliesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpRepliesSent.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpRepliesSent.setDescription("The total number query reply packets that have been sent to all EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured for the EIGRP AS.")
_CEigrpRepliesRcvd_Type = Counter32
_CEigrpRepliesRcvd_Object = MibTableColumn
cEigrpRepliesRcvd = _CEigrpRepliesRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 10),
    _CEigrpRepliesRcvd_Type()
)
cEigrpRepliesRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpRepliesRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpRepliesRcvd.setDescription("The total number query reply packets that have been received from all EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured for the EIGRP AS.")
_CEigrpAcksSent_Type = Counter32
_CEigrpAcksSent_Object = MibTableColumn
cEigrpAcksSent = _CEigrpAcksSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 11),
    _CEigrpAcksSent_Type()
)
cEigrpAcksSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpAcksSent.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpAcksSent.setDescription("The total number packet acknowledgements that have been sent to all EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured for the EIGRP AS.")
_CEigrpAcksRcvd_Type = Counter32
_CEigrpAcksRcvd_Object = MibTableColumn
cEigrpAcksRcvd = _CEigrpAcksRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 12),
    _CEigrpAcksRcvd_Type()
)
cEigrpAcksRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpAcksRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpAcksRcvd.setDescription("The total number packet acknowledgements that have been received from all EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured for the EIGRP AS.")
_CEigrpInputQHighMark_Type = Unsigned32
_CEigrpInputQHighMark_Object = MibTableColumn
cEigrpInputQHighMark = _CEigrpInputQHighMark_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 13),
    _CEigrpInputQHighMark_Type()
)
cEigrpInputQHighMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpInputQHighMark.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpInputQHighMark.setDescription("The highest number of EIGRP packets in the input queue waiting to be processed internally addressed to this AS.")
_CEigrpInputQDrops_Type = Counter32
_CEigrpInputQDrops_Object = MibTableColumn
cEigrpInputQDrops = _CEigrpInputQDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 14),
    _CEigrpInputQDrops_Type()
)
cEigrpInputQDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpInputQDrops.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpInputQDrops.setDescription("The number of EIGRP packets dropped from the input queue due to it being full within the AS.")
_CEigrpSiaQueriesSent_Type = Counter32
_CEigrpSiaQueriesSent_Object = MibTableColumn
cEigrpSiaQueriesSent = _CEigrpSiaQueriesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 15),
    _CEigrpSiaQueriesSent_Type()
)
cEigrpSiaQueriesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpSiaQueriesSent.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpSiaQueriesSent.setDescription("The total number of Stuck-In-Active (SIA) query packets sent to all EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured for the EIGRP AS.")
_CEigrpSiaQueriesRcvd_Type = Counter32
_CEigrpSiaQueriesRcvd_Object = MibTableColumn
cEigrpSiaQueriesRcvd = _CEigrpSiaQueriesRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 16),
    _CEigrpSiaQueriesRcvd_Type()
)
cEigrpSiaQueriesRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpSiaQueriesRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpSiaQueriesRcvd.setDescription("The total number of Stuck-In-Active (SIA) query packets received from all EIGRP neighbors formed on all interfaces whose IP addresses fall under networks configured for the EIGRP AS.")
_CEigrpAsRouterIdType_Type = InetAddressType
_CEigrpAsRouterIdType_Object = MibTableColumn
cEigrpAsRouterIdType = _CEigrpAsRouterIdType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 17),
    _CEigrpAsRouterIdType_Type()
)
cEigrpAsRouterIdType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpAsRouterIdType.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpAsRouterIdType.setDescription("The format of the router-id configured or automatically selected for the EIGRP AS.")
_CEigrpAsRouterId_Type = InetAddress
_CEigrpAsRouterId_Object = MibTableColumn
cEigrpAsRouterId = _CEigrpAsRouterId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 18),
    _CEigrpAsRouterId_Type()
)
cEigrpAsRouterId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpAsRouterId.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpAsRouterId.setDescription("The router-id configured or automatically selected for the EIGRP AS. Each EIGRP routing process has a unique router-id selected from each autonomous system configured. The format is governed by object cEigrpAsRouterIdType.")
_CEigrpTopoRoutes_Type = Counter32
_CEigrpTopoRoutes_Object = MibTableColumn
cEigrpTopoRoutes = _CEigrpTopoRoutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 19),
    _CEigrpTopoRoutes_Type()
)
cEigrpTopoRoutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpTopoRoutes.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpTopoRoutes.setDescription("The total number of EIGRP derived routes currently existing in the topology table for the AS.")
_CEigrpHeadSerial_Type = Counter64
_CEigrpHeadSerial_Object = MibTableColumn
cEigrpHeadSerial = _CEigrpHeadSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 20),
    _CEigrpHeadSerial_Type()
)
cEigrpHeadSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpHeadSerial.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpHeadSerial.setDescription("Routes in a topology table for an AS are assigned serial numbers and are sequenced internally as they are inserted and deleted. The serial number of the first route in that internal sequence is called the head serial number. Each AS has its own topology table, and its own serial number space, each of which begins with the value 1. A serial number of zero implies that there are no routes in the topology.")
_CEigrpNextSerial_Type = Counter64
_CEigrpNextSerial_Object = MibTableColumn
cEigrpNextSerial = _CEigrpNextSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 21),
    _CEigrpNextSerial_Type()
)
cEigrpNextSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpNextSerial.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpNextSerial.setDescription("The serial number that would be assigned to the next new or changed route in the topology table for the AS.")
_CEigrpXmitPendReplies_Type = Unsigned32
_CEigrpXmitPendReplies_Object = MibTableColumn
cEigrpXmitPendReplies = _CEigrpXmitPendReplies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 22),
    _CEigrpXmitPendReplies_Type()
)
cEigrpXmitPendReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpXmitPendReplies.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpXmitPendReplies.setDescription("When alternate route query packets are sent to adjacent EIGRP peers in an AS, replies are expected. This object is the total number of outstanding replies expected to queries that have been sent to peers in the current AS. It remains at zero most of the time until an EIGRP route becomes active.")
_CEigrpXmitDummies_Type = Unsigned32
_CEigrpXmitDummies_Object = MibTableColumn
cEigrpXmitDummies = _CEigrpXmitDummies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 2, 1, 1, 23),
    _CEigrpXmitDummies_Type()
)
cEigrpXmitDummies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpXmitDummies.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpXmitDummies.setDescription("A dummy is a temporary internal entity used as a place holder in the topology table for an AS. They are not transmitted in routing updates. This is the total number currently in existence associated with the AS.")
_CEigrpTopologyInfo_ObjectIdentity = ObjectIdentity
cEigrpTopologyInfo = _CEigrpTopologyInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3)
)
_CEigrpTopoTable_Object = MibTable
cEigrpTopoTable = _CEigrpTopoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cEigrpTopoTable.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpTopoTable.setDescription("The table of EIGRP routes and their associated attributes for an Autonomous System (AS) configured in a VPN is called a topology table. All route entries in the topology table will be indexed by IP network type, IP network number and network mask (prefix) size.")
_CEigrpTopoEntry_Object = MibTableRow
cEigrpTopoEntry = _CEigrpTopoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1)
)
cEigrpTopoEntry.setIndexNames(
    (0, "CISCO-EIGRP-MIB", "cEigrpVpnId"),
    (0, "CISCO-EIGRP-MIB", "cEigrpAsNumber"),
    (0, "CISCO-EIGRP-MIB", "cEigrpDestNetType"),
    (0, "CISCO-EIGRP-MIB", "cEigrpDestNet"),
    (0, "CISCO-EIGRP-MIB", "cEigrpDestNetPrefixLen"),
)
if mibBuilder.loadTexts:
    cEigrpTopoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpTopoEntry.setDescription("The entry for a single EIGRP topology table in the given AS.")
_CEigrpDestNetType_Type = InetAddressType
_CEigrpDestNetType_Object = MibTableColumn
cEigrpDestNetType = _CEigrpDestNetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 1),
    _CEigrpDestNetType_Type()
)
cEigrpDestNetType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cEigrpDestNetType.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpDestNetType.setDescription("The format of the destination IP network number for a single route in the topology table in the AS specified in cEigrpDestNet.")
_CEigrpDestNet_Type = InetAddress
_CEigrpDestNet_Object = MibTableColumn
cEigrpDestNet = _CEigrpDestNet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 2),
    _CEigrpDestNet_Type()
)
cEigrpDestNet.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cEigrpDestNet.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpDestNet.setDescription("The destination IP network number for a single route in the topology table in the AS. The format is governed by object cEigrpDestNetType.")
_CEigrpDestNetPrefixLen_Type = InetAddressPrefixLength
_CEigrpDestNetPrefixLen_Object = MibTableColumn
cEigrpDestNetPrefixLen = _CEigrpDestNetPrefixLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 4),
    _CEigrpDestNetPrefixLen_Type()
)
cEigrpDestNetPrefixLen.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cEigrpDestNetPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpDestNetPrefixLen.setDescription("The prefix length associated with the destination IP network address for a single route in the topology table in the AS. The format is governed by the object cEigrpDestNetType.")
_CEigrpActive_Type = TruthValue
_CEigrpActive_Object = MibTableColumn
cEigrpActive = _CEigrpActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 5),
    _CEigrpActive_Type()
)
cEigrpActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpActive.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpActive.setDescription("A value of true(1) indicates the route to the destination network has failed and an active (query) search for an alternative path is in progress. A value of false(2) indicates the route is stable (passive).")
_CEigrpStuckInActive_Type = TruthValue
_CEigrpStuckInActive_Object = MibTableColumn
cEigrpStuckInActive = _CEigrpStuckInActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 6),
    _CEigrpStuckInActive_Type()
)
cEigrpStuckInActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpStuckInActive.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpStuckInActive.setDescription("A value of true(1) indicates that that this route which is in active state (cEigrpActive = true(1)) has not received any replies to queries for alternate paths, and a second EIGRP route query, called a stuck-in-active query, has now been sent.")
_CEigrpDestSuccessors_Type = Unsigned32
_CEigrpDestSuccessors_Object = MibTableColumn
cEigrpDestSuccessors = _CEigrpDestSuccessors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 7),
    _CEigrpDestSuccessors_Type()
)
cEigrpDestSuccessors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpDestSuccessors.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpDestSuccessors.setDescription("A successor is the next routing hop for a path to the destination IP network number for a single route in the topology table in the AS. There can be several potential successors if there are multiple paths to the destination. This is the total number of successors for a topology entry.")
_CEigrpFdistance_Type = Unsigned32
_CEigrpFdistance_Object = MibTableColumn
cEigrpFdistance = _CEigrpFdistance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 8),
    _CEigrpFdistance_Type()
)
cEigrpFdistance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpFdistance.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpFdistance.setDescription("The feasibility (best) distance is the minimum distance from this router to the destination IP network in this topology entry. The feasibility distance is used in determining the best successor for a path to the destination network.")
_CEigrpRouteOriginType_Type = SnmpAdminString
_CEigrpRouteOriginType_Object = MibTableColumn
cEigrpRouteOriginType = _CEigrpRouteOriginType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 9),
    _CEigrpRouteOriginType_Type()
)
cEigrpRouteOriginType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpRouteOriginType.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpRouteOriginType.setDescription("This is a text string describing the internal origin of the EIGRP route represented by the topology entry.")
_CEigrpRouteOriginAddrType_Type = InetAddressType
_CEigrpRouteOriginAddrType_Object = MibTableColumn
cEigrpRouteOriginAddrType = _CEigrpRouteOriginAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 10),
    _CEigrpRouteOriginAddrType_Type()
)
cEigrpRouteOriginAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpRouteOriginAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpRouteOriginAddrType.setDescription("The format of the IP address defined as the origin of this topology route entry.")
_CEigrpRouteOriginAddr_Type = InetAddress
_CEigrpRouteOriginAddr_Object = MibTableColumn
cEigrpRouteOriginAddr = _CEigrpRouteOriginAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 11),
    _CEigrpRouteOriginAddr_Type()
)
cEigrpRouteOriginAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpRouteOriginAddr.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpRouteOriginAddr.setDescription("If the origin of the topology route entry is external to this router, then this object is the IP address of the router from which it originated. The format is governed by object cEigrpRouteOriginAddrType.")
_CEigrpNextHopAddressType_Type = InetAddressType
_CEigrpNextHopAddressType_Object = MibTableColumn
cEigrpNextHopAddressType = _CEigrpNextHopAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 12),
    _CEigrpNextHopAddressType_Type()
)
cEigrpNextHopAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpNextHopAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpNextHopAddressType.setDescription("The format of the next hop IP address for the route represented by the topology entry.")
_CEigrpNextHopAddress_Type = InetAddress
_CEigrpNextHopAddress_Object = MibTableColumn
cEigrpNextHopAddress = _CEigrpNextHopAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 13),
    _CEigrpNextHopAddress_Type()
)
cEigrpNextHopAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpNextHopAddress.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpNextHopAddress.setDescription("This is the next hop IP address for the route represented by the topology entry. The next hop is where network traffic will be routed to in order to reach the destination network for this topology entry. The format is governed by cEigrpNextHopAddressType.")
_CEigrpNextHopInterface_Type = SnmpAdminString
_CEigrpNextHopInterface_Object = MibTableColumn
cEigrpNextHopInterface = _CEigrpNextHopInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 14),
    _CEigrpNextHopInterface_Type()
)
cEigrpNextHopInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpNextHopInterface.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpNextHopInterface.setDescription("The interface through which the next hop IP address is reached to send network traffic to the destination network represented by the topology entry.")
_CEigrpDistance_Type = Unsigned32
_CEigrpDistance_Object = MibTableColumn
cEigrpDistance = _CEigrpDistance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 15),
    _CEigrpDistance_Type()
)
cEigrpDistance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpDistance.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpDistance.setDescription("The computed distance to the destination network entry from this router.")
_CEigrpReportDistance_Type = Unsigned32
_CEigrpReportDistance_Object = MibTableColumn
cEigrpReportDistance = _CEigrpReportDistance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 16),
    _CEigrpReportDistance_Type()
)
cEigrpReportDistance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpReportDistance.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpReportDistance.setDescription("The computed distance to the destination network in the topology entry reported to this router by the originator of this route.")
_CEigrpFdistanceWide_Type = Counter64
_CEigrpFdistanceWide_Object = MibTableColumn
cEigrpFdistanceWide = _CEigrpFdistanceWide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 17),
    _CEigrpFdistanceWide_Type()
)
cEigrpFdistanceWide.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpFdistanceWide.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpFdistanceWide.setDescription("The feasibility (best) distance is the minimum distance from this router to the destination IP network in this topology entry. The feasibility distance is used in determining the best successor for a path to the destination network. This is the Wide Metric 64-bit value and not the RIB-scaled 32-bit value.")
_CEigrpDistanceWide_Type = Counter64
_CEigrpDistanceWide_Object = MibTableColumn
cEigrpDistanceWide = _CEigrpDistanceWide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 18),
    _CEigrpDistanceWide_Type()
)
cEigrpDistanceWide.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpDistanceWide.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpDistanceWide.setDescription("The computed distance to the destination network entry from this router. This is the Wide Metric 64-bit value and not the RIB-scaled 32-bit value.")
_CEigrpReportDistanceWide_Type = Counter64
_CEigrpReportDistanceWide_Object = MibTableColumn
cEigrpReportDistanceWide = _CEigrpReportDistanceWide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 3, 1, 1, 19),
    _CEigrpReportDistanceWide_Type()
)
cEigrpReportDistanceWide.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpReportDistanceWide.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpReportDistanceWide.setDescription("The computed distance to the destination network in the topology entry reported to this router by the originator of this route. This is the Wide Metric 64-bit value and not the RIB-scaled 32-bit value.")
_CEigrpPeerInfo_ObjectIdentity = ObjectIdentity
cEigrpPeerInfo = _CEigrpPeerInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4)
)
_CEigrpPeerTable_Object = MibTable
cEigrpPeerTable = _CEigrpPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cEigrpPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpPeerTable.setDescription("The table of established EIGRP peers (neighbors) in the selected autonomous system. Peers are indexed by their unique internal handle id, as well as the AS number and VPN id. The peer entry is removed from the table if the peer is declared down.")
_CEigrpPeerEntry_Object = MibTableRow
cEigrpPeerEntry = _CEigrpPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1)
)
cEigrpPeerEntry.setIndexNames(
    (0, "CISCO-EIGRP-MIB", "cEigrpVpnId"),
    (0, "CISCO-EIGRP-MIB", "cEigrpAsNumber"),
    (0, "CISCO-EIGRP-MIB", "cEigrpHandle"),
)
if mibBuilder.loadTexts:
    cEigrpPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpPeerEntry.setDescription("Statistics and operational parameters for a single peer in the AS.")
_CEigrpHandle_Type = Unsigned32
_CEigrpHandle_Object = MibTableColumn
cEigrpHandle = _CEigrpHandle_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 1),
    _CEigrpHandle_Type()
)
cEigrpHandle.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cEigrpHandle.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpHandle.setDescription("The unique internal identifier for the peer in the AS. This is a unique value among peer entries in a selected table.")
_CEigrpPeerAddrType_Type = InetAddressType
_CEigrpPeerAddrType_Object = MibTableColumn
cEigrpPeerAddrType = _CEigrpPeerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 2),
    _CEigrpPeerAddrType_Type()
)
cEigrpPeerAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpPeerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpPeerAddrType.setDescription("The format of the remote source IP address used by the peer to establish the EIGRP adjacency with this router.")
_CEigrpPeerAddr_Type = InetAddress
_CEigrpPeerAddr_Object = MibTableColumn
cEigrpPeerAddr = _CEigrpPeerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 3),
    _CEigrpPeerAddr_Type()
)
cEigrpPeerAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpPeerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpPeerAddr.setDescription("The source IP address used by the peer to establish the EIGRP adjacency with this router. The format is governed by object cEigrpPeerAddrType.")
_CEigrpPeerIfIndex_Type = InterfaceIndexOrZero
_CEigrpPeerIfIndex_Object = MibTableColumn
cEigrpPeerIfIndex = _CEigrpPeerIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 4),
    _CEigrpPeerIfIndex_Type()
)
cEigrpPeerIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpPeerIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpPeerIfIndex.setDescription("The ifIndex of the interface on this router through which this peer can be reached.")
_CEigrpHoldTime_Type = Unsigned32
_CEigrpHoldTime_Object = MibTableColumn
cEigrpHoldTime = _CEigrpHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 5),
    _CEigrpHoldTime_Type()
)
cEigrpHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cEigrpHoldTime.setDescription("The count-down timer indicating how much time must pass without receiving a hello packet from this EIGRP peer before this router declares the peer down. A peer declared as down is removed from the table and is no longer visible.")
_CEigrpUpTime_Type = EigrpUpTimeString
_CEigrpUpTime_Object = MibTableColumn
cEigrpUpTime = _CEigrpUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 6),
    _CEigrpUpTime_Type()
)
cEigrpUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpUpTime.setDescription("The elapsed time since the EIGRP adjacency was first established with the peer.")
_CEigrpSrtt_Type = Unsigned32
_CEigrpSrtt_Object = MibTableColumn
cEigrpSrtt = _CEigrpSrtt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 7),
    _CEigrpSrtt_Type()
)
cEigrpSrtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpSrtt.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpSrtt.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cEigrpSrtt.setDescription("The computed smooth round trip time for packets to and from the peer.")
_CEigrpRto_Type = Unsigned32
_CEigrpRto_Object = MibTableColumn
cEigrpRto = _CEigrpRto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 8),
    _CEigrpRto_Type()
)
cEigrpRto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpRto.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpRto.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cEigrpRto.setDescription("The computed retransmission timeout for the peer. This value is computed over time as packets are sent to the peer and acknowledgements are received from it, and is the amount of time to wait before resending a packet from the retransmission queue to the peer when an expected acknowledgement has not been received.")
_CEigrpPktsEnqueued_Type = Unsigned32
_CEigrpPktsEnqueued_Object = MibTableColumn
cEigrpPktsEnqueued = _CEigrpPktsEnqueued_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 9),
    _CEigrpPktsEnqueued_Type()
)
cEigrpPktsEnqueued.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpPktsEnqueued.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpPktsEnqueued.setDescription("The number of any EIGRP packets currently enqueued waiting to be sent to this peer.")
_CEigrpLastSeq_Type = Unsigned32
_CEigrpLastSeq_Object = MibTableColumn
cEigrpLastSeq = _CEigrpLastSeq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 10),
    _CEigrpLastSeq_Type()
)
cEigrpLastSeq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpLastSeq.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpLastSeq.setDescription("All transmitted EIGRP packets have a sequence number assigned. This is the sequence number of the last EIGRP packet sent to this peer.")
_CEigrpVersion_Type = EigrpVersionString
_CEigrpVersion_Object = MibTableColumn
cEigrpVersion = _CEigrpVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 11),
    _CEigrpVersion_Type()
)
cEigrpVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpVersion.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpVersion.setDescription("The EIGRP version information reported by the remote peer.")
_CEigrpRetrans_Type = Counter32
_CEigrpRetrans_Object = MibTableColumn
cEigrpRetrans = _CEigrpRetrans_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 12),
    _CEigrpRetrans_Type()
)
cEigrpRetrans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpRetrans.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpRetrans.setDescription("The cumulative number of retransmissions to this peer during the period that the peer adjacency has remained up.")
_CEigrpRetries_Type = Unsigned32
_CEigrpRetries_Object = MibTableColumn
cEigrpRetries = _CEigrpRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 4, 1, 1, 13),
    _CEigrpRetries_Type()
)
cEigrpRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpRetries.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpRetries.setDescription("The number of times the current unacknowledged packet has been retried, i.e. resent to this peer to be acknowledged.")
_CEigrpInterfaceInfo_ObjectIdentity = ObjectIdentity
cEigrpInterfaceInfo = _CEigrpInterfaceInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5)
)
_CEigrpInterfaceTable_Object = MibTable
cEigrpInterfaceTable = _CEigrpInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cEigrpInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpInterfaceTable.setDescription("The table of interfaces over which EIGRP is running, and their associated statistics. This table is independent of whether any peer adjacencies have been formed over the interfaces or not. Interfaces running EIGRP are determined by whether their assigned IP addresses fall within configured EIGRP network statements.")
_CEigrpInterfaceEntry_Object = MibTableRow
cEigrpInterfaceEntry = _CEigrpInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1)
)
cEigrpInterfaceEntry.setIndexNames(
    (0, "CISCO-EIGRP-MIB", "cEigrpVpnId"),
    (0, "CISCO-EIGRP-MIB", "cEigrpAsNumber"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cEigrpInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpInterfaceEntry.setDescription("Information for a single interface running EIGRP in the AS and VPN.")
_CEigrpPeerCount_Type = Gauge32
_CEigrpPeerCount_Object = MibTableColumn
cEigrpPeerCount = _CEigrpPeerCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 3),
    _CEigrpPeerCount_Type()
)
cEigrpPeerCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpPeerCount.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpPeerCount.setDescription("The number of EIGRP adjacencies currently formed with peers reached through this interface.")
_CEigrpXmitReliableQ_Type = Gauge32
_CEigrpXmitReliableQ_Object = MibTableColumn
cEigrpXmitReliableQ = _CEigrpXmitReliableQ_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 4),
    _CEigrpXmitReliableQ_Type()
)
cEigrpXmitReliableQ.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpXmitReliableQ.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpXmitReliableQ.setDescription("The number of EIGRP packets currently waiting in the reliable transport (acknowledgement-required) transmission queue to be sent to a peer.")
_CEigrpXmitUnreliableQ_Type = Gauge32
_CEigrpXmitUnreliableQ_Object = MibTableColumn
cEigrpXmitUnreliableQ = _CEigrpXmitUnreliableQ_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 5),
    _CEigrpXmitUnreliableQ_Type()
)
cEigrpXmitUnreliableQ.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpXmitUnreliableQ.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpXmitUnreliableQ.setDescription("The number EIGRP of packets currently waiting in the unreliable transport (no acknowledgement required) transmission queue.")
_CEigrpMeanSrtt_Type = Unsigned32
_CEigrpMeanSrtt_Object = MibTableColumn
cEigrpMeanSrtt = _CEigrpMeanSrtt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 6),
    _CEigrpMeanSrtt_Type()
)
cEigrpMeanSrtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpMeanSrtt.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpMeanSrtt.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cEigrpMeanSrtt.setDescription("The average of all the computed smooth round trip time values for a packet to and from all peers established on this interface.")
_CEigrpPacingReliable_Type = Unsigned32
_CEigrpPacingReliable_Object = MibTableColumn
cEigrpPacingReliable = _CEigrpPacingReliable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 7),
    _CEigrpPacingReliable_Type()
)
cEigrpPacingReliable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpPacingReliable.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpPacingReliable.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cEigrpPacingReliable.setDescription("The configured time interval between EIGRP packet transmissions on the interface when the reliable transport method is used.")
_CEigrpPacingUnreliable_Type = Unsigned32
_CEigrpPacingUnreliable_Object = MibTableColumn
cEigrpPacingUnreliable = _CEigrpPacingUnreliable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 8),
    _CEigrpPacingUnreliable_Type()
)
cEigrpPacingUnreliable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpPacingUnreliable.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpPacingUnreliable.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cEigrpPacingUnreliable.setDescription("The configured time interval between EIGRP packet transmissions on the interface when the unreliable transport method is used.")
_CEigrpMFlowTimer_Type = Unsigned32
_CEigrpMFlowTimer_Object = MibTableColumn
cEigrpMFlowTimer = _CEigrpMFlowTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 9),
    _CEigrpMFlowTimer_Type()
)
cEigrpMFlowTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpMFlowTimer.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpMFlowTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cEigrpMFlowTimer.setDescription("The configured multicast flow control timer value for this interface.")
_CEigrpPendingRoutes_Type = Gauge32
_CEigrpPendingRoutes_Object = MibTableColumn
cEigrpPendingRoutes = _CEigrpPendingRoutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 10),
    _CEigrpPendingRoutes_Type()
)
cEigrpPendingRoutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpPendingRoutes.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpPendingRoutes.setDescription("The number of queued EIGRP routing updates awaiting transmission on this interface.")
_CEigrpHelloInterval_Type = Unsigned32
_CEigrpHelloInterval_Object = MibTableColumn
cEigrpHelloInterval = _CEigrpHelloInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 11),
    _CEigrpHelloInterval_Type()
)
cEigrpHelloInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpHelloInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cEigrpHelloInterval.setDescription("The configured time interval between Hello packet transmissions for this interface.")
_CEigrpXmitNextSerial_Type = Counter64
_CEigrpXmitNextSerial_Object = MibTableColumn
cEigrpXmitNextSerial = _CEigrpXmitNextSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 12),
    _CEigrpXmitNextSerial_Type()
)
cEigrpXmitNextSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpXmitNextSerial.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpXmitNextSerial.setDescription("The serial number of the next EIGRP packet that is to be queued for transmission on this interface.")
_CEigrpUMcasts_Type = Counter32
_CEigrpUMcasts_Object = MibTableColumn
cEigrpUMcasts = _CEigrpUMcasts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 13),
    _CEigrpUMcasts_Type()
)
cEigrpUMcasts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpUMcasts.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpUMcasts.setDescription("The total number of unreliable (no acknowledgement required) EIGRP multicast packets sent on this interface.")
_CEigrpRMcasts_Type = Counter32
_CEigrpRMcasts_Object = MibTableColumn
cEigrpRMcasts = _CEigrpRMcasts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 14),
    _CEigrpRMcasts_Type()
)
cEigrpRMcasts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpRMcasts.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpRMcasts.setDescription("The total number of reliable (acknowledgement required) EIGRP multicast packets sent on this interface.")
_CEigrpUUcasts_Type = Counter32
_CEigrpUUcasts_Object = MibTableColumn
cEigrpUUcasts = _CEigrpUUcasts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 15),
    _CEigrpUUcasts_Type()
)
cEigrpUUcasts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpUUcasts.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpUUcasts.setDescription("The total number of unreliable (no acknowledgement required) EIGRP unicast packets sent on this interface.")
_CEigrpRUcasts_Type = Counter32
_CEigrpRUcasts_Object = MibTableColumn
cEigrpRUcasts = _CEigrpRUcasts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 16),
    _CEigrpRUcasts_Type()
)
cEigrpRUcasts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpRUcasts.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpRUcasts.setDescription("The total number of reliable (acknowledgement required) unicast packets sent on this interface.")
_CEigrpMcastExcepts_Type = Counter32
_CEigrpMcastExcepts_Object = MibTableColumn
cEigrpMcastExcepts = _CEigrpMcastExcepts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 17),
    _CEigrpMcastExcepts_Type()
)
cEigrpMcastExcepts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpMcastExcepts.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpMcastExcepts.setDescription("The total number of EIGRP multicast exception transmissions that have occurred on this interface.")
_CEigrpCRpkts_Type = Counter32
_CEigrpCRpkts_Object = MibTableColumn
cEigrpCRpkts = _CEigrpCRpkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 18),
    _CEigrpCRpkts_Type()
)
cEigrpCRpkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpCRpkts.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpCRpkts.setDescription("The total number EIGRP Conditional-Receive packets sent on this interface.")
_CEigrpAcksSuppressed_Type = Counter32
_CEigrpAcksSuppressed_Object = MibTableColumn
cEigrpAcksSuppressed = _CEigrpAcksSuppressed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 19),
    _CEigrpAcksSuppressed_Type()
)
cEigrpAcksSuppressed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpAcksSuppressed.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpAcksSuppressed.setDescription("The total number of individual EIGRP acknowledgement packets that have been suppressed and combined in an already enqueued outbound reliable packet on this interface.")
_CEigrpRetransSent_Type = Counter32
_CEigrpRetransSent_Object = MibTableColumn
cEigrpRetransSent = _CEigrpRetransSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 20),
    _CEigrpRetransSent_Type()
)
cEigrpRetransSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpRetransSent.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpRetransSent.setDescription("The total number EIGRP packet retransmissions sent on the interface.")
_CEigrpOOSrvcd_Type = Counter32
_CEigrpOOSrvcd_Object = MibTableColumn
cEigrpOOSrvcd = _CEigrpOOSrvcd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 21),
    _CEigrpOOSrvcd_Type()
)
cEigrpOOSrvcd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpOOSrvcd.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpOOSrvcd.setDescription("The total number of out-of-sequence EIGRP packets received.")


class _CEigrpAuthMode_Type(Integer32):
    """Custom type cEigrpAuthMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("md5", 2))
    )


_CEigrpAuthMode_Type.__name__ = "Integer32"
_CEigrpAuthMode_Object = MibTableColumn
cEigrpAuthMode = _CEigrpAuthMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 22),
    _CEigrpAuthMode_Type()
)
cEigrpAuthMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpAuthMode.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpAuthMode.setDescription("The EIGRP authentication mode of the interface. none : no authentication enabled on the interface md5 : MD5 authentication enabled on the interface")
_CEigrpAuthKeyChain_Type = SnmpAdminString
_CEigrpAuthKeyChain_Object = MibTableColumn
cEigrpAuthKeyChain = _CEigrpAuthKeyChain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 1, 5, 1, 1, 23),
    _CEigrpAuthKeyChain_Type()
)
cEigrpAuthKeyChain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cEigrpAuthKeyChain.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpAuthKeyChain.setDescription("The name of the authentication key-chain configured on this interface. The key-chain is a reference to which set of secret keys are to be accessed in order to determine which secret key string to use. The key chain name is not the secret key string password and can also be used in other routing protocols, such as RIP and ISIS.")
_CEigrpMIBConformance_ObjectIdentity = ObjectIdentity
cEigrpMIBConformance = _CEigrpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2)
)
_CEigrpMIBCompliances_ObjectIdentity = ObjectIdentity
cEigrpMIBCompliances = _CEigrpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2, 1)
)
_CEigrpMIBGroups_ObjectIdentity = ObjectIdentity
cEigrpMIBGroups = _CEigrpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2, 2)
)

# Managed Objects groups

cEigrpVpnDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2, 2, 1)
)
cEigrpVpnDataGroup.setObjects(
    ("CISCO-EIGRP-MIB", "cEigrpVpnName")
)
if mibBuilder.loadTexts:
    cEigrpVpnDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpVpnDataGroup.setDescription("The collection of VPN names which have been configured with one or more EIGRP autonmous systems.")

cEigrpTrafficStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2, 2, 2)
)
cEigrpTrafficStatsGroup.setObjects(
      *(("CISCO-EIGRP-MIB", "cEigrpHellosSent"),
        ("CISCO-EIGRP-MIB", "cEigrpHellosRcvd"),
        ("CISCO-EIGRP-MIB", "cEigrpUpdatesSent"),
        ("CISCO-EIGRP-MIB", "cEigrpUpdatesRcvd"),
        ("CISCO-EIGRP-MIB", "cEigrpQueriesSent"),
        ("CISCO-EIGRP-MIB", "cEigrpQueriesRcvd"),
        ("CISCO-EIGRP-MIB", "cEigrpRepliesSent"),
        ("CISCO-EIGRP-MIB", "cEigrpRepliesRcvd"),
        ("CISCO-EIGRP-MIB", "cEigrpAcksSent"),
        ("CISCO-EIGRP-MIB", "cEigrpAcksRcvd"),
        ("CISCO-EIGRP-MIB", "cEigrpInputQHighMark"),
        ("CISCO-EIGRP-MIB", "cEigrpInputQDrops"),
        ("CISCO-EIGRP-MIB", "cEigrpSiaQueriesSent"),
        ("CISCO-EIGRP-MIB", "cEigrpSiaQueriesRcvd"))
)
if mibBuilder.loadTexts:
    cEigrpTrafficStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpTrafficStatsGroup.setDescription("A collection of objects providing management information regarding collective EIGRP packet statistics for all EIGRP autonomous systems configured.")

cEigrpInterfaceDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2, 2, 3)
)
cEigrpInterfaceDataGroup.setObjects(
      *(("CISCO-EIGRP-MIB", "cEigrpPeerCount"),
        ("CISCO-EIGRP-MIB", "cEigrpXmitReliableQ"),
        ("CISCO-EIGRP-MIB", "cEigrpXmitUnreliableQ"),
        ("CISCO-EIGRP-MIB", "cEigrpMeanSrtt"),
        ("CISCO-EIGRP-MIB", "cEigrpPacingReliable"),
        ("CISCO-EIGRP-MIB", "cEigrpPacingUnreliable"),
        ("CISCO-EIGRP-MIB", "cEigrpMFlowTimer"),
        ("CISCO-EIGRP-MIB", "cEigrpPendingRoutes"),
        ("CISCO-EIGRP-MIB", "cEigrpHelloInterval"),
        ("CISCO-EIGRP-MIB", "cEigrpXmitNextSerial"),
        ("CISCO-EIGRP-MIB", "cEigrpUMcasts"),
        ("CISCO-EIGRP-MIB", "cEigrpRMcasts"),
        ("CISCO-EIGRP-MIB", "cEigrpUUcasts"),
        ("CISCO-EIGRP-MIB", "cEigrpRUcasts"),
        ("CISCO-EIGRP-MIB", "cEigrpMcastExcepts"),
        ("CISCO-EIGRP-MIB", "cEigrpCRpkts"),
        ("CISCO-EIGRP-MIB", "cEigrpAcksSuppressed"),
        ("CISCO-EIGRP-MIB", "cEigrpRetransSent"),
        ("CISCO-EIGRP-MIB", "cEigrpOOSrvcd"),
        ("CISCO-EIGRP-MIB", "cEigrpAuthMode"),
        ("CISCO-EIGRP-MIB", "cEigrpAuthKeyChain"))
)
if mibBuilder.loadTexts:
    cEigrpInterfaceDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpInterfaceDataGroup.setDescription("A collection of objects providing management information for interfaces over which EIGRP is configured and running.")

cEigrpPeerDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2, 2, 4)
)
cEigrpPeerDataGroup.setObjects(
      *(("CISCO-EIGRP-MIB", "cEigrpNbrCount"),
        ("CISCO-EIGRP-MIB", "cEigrpPeerAddrType"),
        ("CISCO-EIGRP-MIB", "cEigrpPeerAddr"),
        ("CISCO-EIGRP-MIB", "cEigrpPeerIfIndex"),
        ("CISCO-EIGRP-MIB", "cEigrpHoldTime"),
        ("CISCO-EIGRP-MIB", "cEigrpUpTime"),
        ("CISCO-EIGRP-MIB", "cEigrpSrtt"),
        ("CISCO-EIGRP-MIB", "cEigrpRto"),
        ("CISCO-EIGRP-MIB", "cEigrpPktsEnqueued"),
        ("CISCO-EIGRP-MIB", "cEigrpLastSeq"),
        ("CISCO-EIGRP-MIB", "cEigrpVersion"),
        ("CISCO-EIGRP-MIB", "cEigrpRetrans"),
        ("CISCO-EIGRP-MIB", "cEigrpRetries"))
)
if mibBuilder.loadTexts:
    cEigrpPeerDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpPeerDataGroup.setDescription("A collection of objects providing management information for EIGRP peer adjacencies formed in the EIGRP autonoumous systems.")

cEigrpTopoDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2, 2, 5)
)
cEigrpTopoDataGroup.setObjects(
      *(("CISCO-EIGRP-MIB", "cEigrpAsRouterId"),
        ("CISCO-EIGRP-MIB", "cEigrpAsRouterIdType"),
        ("CISCO-EIGRP-MIB", "cEigrpTopoRoutes"),
        ("CISCO-EIGRP-MIB", "cEigrpHeadSerial"),
        ("CISCO-EIGRP-MIB", "cEigrpNextSerial"),
        ("CISCO-EIGRP-MIB", "cEigrpXmitPendReplies"),
        ("CISCO-EIGRP-MIB", "cEigrpXmitDummies"),
        ("CISCO-EIGRP-MIB", "cEigrpActive"),
        ("CISCO-EIGRP-MIB", "cEigrpStuckInActive"),
        ("CISCO-EIGRP-MIB", "cEigrpDestSuccessors"),
        ("CISCO-EIGRP-MIB", "cEigrpFdistance"),
        ("CISCO-EIGRP-MIB", "cEigrpRouteOriginType"),
        ("CISCO-EIGRP-MIB", "cEigrpRouteOriginAddrType"),
        ("CISCO-EIGRP-MIB", "cEigrpRouteOriginAddr"),
        ("CISCO-EIGRP-MIB", "cEigrpNextHopAddressType"),
        ("CISCO-EIGRP-MIB", "cEigrpNextHopAddress"),
        ("CISCO-EIGRP-MIB", "cEigrpNextHopInterface"),
        ("CISCO-EIGRP-MIB", "cEigrpDistance"),
        ("CISCO-EIGRP-MIB", "cEigrpReportDistance"))
)
if mibBuilder.loadTexts:
    cEigrpTopoDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpTopoDataGroup.setDescription("A collection of objects providing management information for EIGRP topology routes derived within autonomous systems and received in updates from EIGRP neighbors.")

cEigrpTopoDataGroupSupR01 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2, 2, 8)
)
cEigrpTopoDataGroupSupR01.setObjects(
      *(("CISCO-EIGRP-MIB", "cEigrpFdistanceWide"),
        ("CISCO-EIGRP-MIB", "cEigrpDistanceWide"),
        ("CISCO-EIGRP-MIB", "cEigrpReportDistanceWide"))
)
if mibBuilder.loadTexts:
    cEigrpTopoDataGroupSupR01.setStatus("current")
if mibBuilder.loadTexts:
    cEigrpTopoDataGroupSupR01.setDescription("Collection of objects providing wide metric management information for EIGRP topology routes that supplement the cEIGRPTopoDataGroup.")


# Notification objects

cEigrpAuthFailureEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 0, 1)
)
cEigrpAuthFailureEvent.setObjects(
      *(("CISCO-EIGRP-MIB", "cEigrpPeerAddrType"),
        ("CISCO-EIGRP-MIB", "cEigrpPeerAddr"))
)
if mibBuilder.loadTexts:
    cEigrpAuthFailureEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEigrpAuthFailureEvent.setDescription("This notification is sent when EIGRP MD5 authentication is enabled on any interface and peer adjacencies are formed, and any adjacencies go down as a result of an authentication failure.")

cEigrpRouteStuckInActive = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 0, 2)
)
cEigrpRouteStuckInActive.setObjects(
      *(("CISCO-EIGRP-MIB", "cEigrpPeerAddrType"),
        ("CISCO-EIGRP-MIB", "cEigrpPeerAddr"),
        ("CISCO-EIGRP-MIB", "cEigrpStuckInActive"))
)
if mibBuilder.loadTexts:
    cEigrpRouteStuckInActive.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEigrpRouteStuckInActive.setDescription("This notification is sent when a route in the topology table is stuck in an active state. During the query phase for a new route to a destination network, a route is described as being in the active state if when an alternate path is actively being sought, no replies are received to normal queries or stuck-in-active queries.")

cEigrpNbrDownEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 0, 3)
)
cEigrpNbrDownEvent.setObjects(
      *(("CISCO-EIGRP-MIB", "cEigrpPeerAddrType"),
        ("CISCO-EIGRP-MIB", "cEigrpPeerAddr"))
)
if mibBuilder.loadTexts:
    cEigrpNbrDownEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEigrpNbrDownEvent.setDescription("This notification is sent when any EIGRP peer adjacency goes down.")


# Notifications groups

cEigrpNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2, 2, 6)
)
cEigrpNotificationsGroup.setObjects(
      *(("CISCO-EIGRP-MIB", "cEigrpAuthFailureEvent"),
        ("CISCO-EIGRP-MIB", "cEigrpRouteStuckInActive"))
)
if mibBuilder.loadTexts:
    cEigrpNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEigrpNotificationsGroup.setDescription("Group of notifications on EIGRP routers.")

cEigrpNotificationsGroupSupR01 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2, 2, 7)
)
cEigrpNotificationsGroupSupR01.setObjects(
    ("CISCO-EIGRP-MIB", "cEigrpNbrDownEvent")
)
if mibBuilder.loadTexts:
    cEigrpNotificationsGroupSupR01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEigrpNotificationsGroupSupR01.setDescription("Additional Notifications that supplement cEigrpNotificationsGroup.")


# Agent capabilities


# Module compliance

cEigrpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2, 1, 1)
)
cEigrpMIBCompliance.setObjects(
      *(("CISCO-EIGRP-MIB", "cEigrpVpnDataGroup"),
        ("CISCO-EIGRP-MIB", "cEigrpTrafficStatsGroup"),
        ("CISCO-EIGRP-MIB", "cEigrpInterfaceDataGroup"),
        ("CISCO-EIGRP-MIB", "cEigrpPeerDataGroup"),
        ("CISCO-EIGRP-MIB", "cEigrpTopoDataGroup"),
        ("CISCO-EIGRP-MIB", "cEigrpNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cEigrpMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cEigrpMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco EIGRP Management MIB.")

cEigrpMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 449, 2, 1, 2)
)
cEigrpMIBComplianceRev1.setObjects(
      *(("CISCO-EIGRP-MIB", "cEigrpVpnDataGroup"),
        ("CISCO-EIGRP-MIB", "cEigrpTrafficStatsGroup"),
        ("CISCO-EIGRP-MIB", "cEigrpInterfaceDataGroup"),
        ("CISCO-EIGRP-MIB", "cEigrpPeerDataGroup"),
        ("CISCO-EIGRP-MIB", "cEigrpTopoDataGroup"),
        ("CISCO-EIGRP-MIB", "cEigrpNotificationsGroup"),
        ("CISCO-EIGRP-MIB", "cEigrpNotificationsGroupSupR01"),
        ("CISCO-EIGRP-MIB", "cEigrpTopoDataGroupSupR01"))
)
if mibBuilder.loadTexts:
    cEigrpMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEigrpMIBComplianceRev1.setDescription("The Revison1 compliance statement for entities which implement the Cisco EIGRP Management MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-EIGRP-MIB",
    **{"EigrpUpTimeString": EigrpUpTimeString,
       "EigrpVersionString": EigrpVersionString,
       "ciscoEigrpMIB": ciscoEigrpMIB,
       "cEigrpMIBNotifications": cEigrpMIBNotifications,
       "cEigrpAuthFailureEvent": cEigrpAuthFailureEvent,
       "cEigrpRouteStuckInActive": cEigrpRouteStuckInActive,
       "cEigrpNbrDownEvent": cEigrpNbrDownEvent,
       "cEigrpMIBObjects": cEigrpMIBObjects,
       "cEigrpVpnInfo": cEigrpVpnInfo,
       "cEigrpVpnTable": cEigrpVpnTable,
       "cEigrpVpnEntry": cEigrpVpnEntry,
       "cEigrpVpnId": cEigrpVpnId,
       "cEigrpVpnName": cEigrpVpnName,
       "cEigrpAsInfo": cEigrpAsInfo,
       "cEigrpTraffStatsTable": cEigrpTraffStatsTable,
       "cEigrpTraffStatsEntry": cEigrpTraffStatsEntry,
       "cEigrpAsNumber": cEigrpAsNumber,
       "cEigrpNbrCount": cEigrpNbrCount,
       "cEigrpHellosSent": cEigrpHellosSent,
       "cEigrpHellosRcvd": cEigrpHellosRcvd,
       "cEigrpUpdatesSent": cEigrpUpdatesSent,
       "cEigrpUpdatesRcvd": cEigrpUpdatesRcvd,
       "cEigrpQueriesSent": cEigrpQueriesSent,
       "cEigrpQueriesRcvd": cEigrpQueriesRcvd,
       "cEigrpRepliesSent": cEigrpRepliesSent,
       "cEigrpRepliesRcvd": cEigrpRepliesRcvd,
       "cEigrpAcksSent": cEigrpAcksSent,
       "cEigrpAcksRcvd": cEigrpAcksRcvd,
       "cEigrpInputQHighMark": cEigrpInputQHighMark,
       "cEigrpInputQDrops": cEigrpInputQDrops,
       "cEigrpSiaQueriesSent": cEigrpSiaQueriesSent,
       "cEigrpSiaQueriesRcvd": cEigrpSiaQueriesRcvd,
       "cEigrpAsRouterIdType": cEigrpAsRouterIdType,
       "cEigrpAsRouterId": cEigrpAsRouterId,
       "cEigrpTopoRoutes": cEigrpTopoRoutes,
       "cEigrpHeadSerial": cEigrpHeadSerial,
       "cEigrpNextSerial": cEigrpNextSerial,
       "cEigrpXmitPendReplies": cEigrpXmitPendReplies,
       "cEigrpXmitDummies": cEigrpXmitDummies,
       "cEigrpTopologyInfo": cEigrpTopologyInfo,
       "cEigrpTopoTable": cEigrpTopoTable,
       "cEigrpTopoEntry": cEigrpTopoEntry,
       "cEigrpDestNetType": cEigrpDestNetType,
       "cEigrpDestNet": cEigrpDestNet,
       "cEigrpDestNetPrefixLen": cEigrpDestNetPrefixLen,
       "cEigrpActive": cEigrpActive,
       "cEigrpStuckInActive": cEigrpStuckInActive,
       "cEigrpDestSuccessors": cEigrpDestSuccessors,
       "cEigrpFdistance": cEigrpFdistance,
       "cEigrpRouteOriginType": cEigrpRouteOriginType,
       "cEigrpRouteOriginAddrType": cEigrpRouteOriginAddrType,
       "cEigrpRouteOriginAddr": cEigrpRouteOriginAddr,
       "cEigrpNextHopAddressType": cEigrpNextHopAddressType,
       "cEigrpNextHopAddress": cEigrpNextHopAddress,
       "cEigrpNextHopInterface": cEigrpNextHopInterface,
       "cEigrpDistance": cEigrpDistance,
       "cEigrpReportDistance": cEigrpReportDistance,
       "cEigrpFdistanceWide": cEigrpFdistanceWide,
       "cEigrpDistanceWide": cEigrpDistanceWide,
       "cEigrpReportDistanceWide": cEigrpReportDistanceWide,
       "cEigrpPeerInfo": cEigrpPeerInfo,
       "cEigrpPeerTable": cEigrpPeerTable,
       "cEigrpPeerEntry": cEigrpPeerEntry,
       "cEigrpHandle": cEigrpHandle,
       "cEigrpPeerAddrType": cEigrpPeerAddrType,
       "cEigrpPeerAddr": cEigrpPeerAddr,
       "cEigrpPeerIfIndex": cEigrpPeerIfIndex,
       "cEigrpHoldTime": cEigrpHoldTime,
       "cEigrpUpTime": cEigrpUpTime,
       "cEigrpSrtt": cEigrpSrtt,
       "cEigrpRto": cEigrpRto,
       "cEigrpPktsEnqueued": cEigrpPktsEnqueued,
       "cEigrpLastSeq": cEigrpLastSeq,
       "cEigrpVersion": cEigrpVersion,
       "cEigrpRetrans": cEigrpRetrans,
       "cEigrpRetries": cEigrpRetries,
       "cEigrpInterfaceInfo": cEigrpInterfaceInfo,
       "cEigrpInterfaceTable": cEigrpInterfaceTable,
       "cEigrpInterfaceEntry": cEigrpInterfaceEntry,
       "cEigrpPeerCount": cEigrpPeerCount,
       "cEigrpXmitReliableQ": cEigrpXmitReliableQ,
       "cEigrpXmitUnreliableQ": cEigrpXmitUnreliableQ,
       "cEigrpMeanSrtt": cEigrpMeanSrtt,
       "cEigrpPacingReliable": cEigrpPacingReliable,
       "cEigrpPacingUnreliable": cEigrpPacingUnreliable,
       "cEigrpMFlowTimer": cEigrpMFlowTimer,
       "cEigrpPendingRoutes": cEigrpPendingRoutes,
       "cEigrpHelloInterval": cEigrpHelloInterval,
       "cEigrpXmitNextSerial": cEigrpXmitNextSerial,
       "cEigrpUMcasts": cEigrpUMcasts,
       "cEigrpRMcasts": cEigrpRMcasts,
       "cEigrpUUcasts": cEigrpUUcasts,
       "cEigrpRUcasts": cEigrpRUcasts,
       "cEigrpMcastExcepts": cEigrpMcastExcepts,
       "cEigrpCRpkts": cEigrpCRpkts,
       "cEigrpAcksSuppressed": cEigrpAcksSuppressed,
       "cEigrpRetransSent": cEigrpRetransSent,
       "cEigrpOOSrvcd": cEigrpOOSrvcd,
       "cEigrpAuthMode": cEigrpAuthMode,
       "cEigrpAuthKeyChain": cEigrpAuthKeyChain,
       "cEigrpMIBConformance": cEigrpMIBConformance,
       "cEigrpMIBCompliances": cEigrpMIBCompliances,
       "cEigrpMIBCompliance": cEigrpMIBCompliance,
       "cEigrpMIBComplianceRev1": cEigrpMIBComplianceRev1,
       "cEigrpMIBGroups": cEigrpMIBGroups,
       "cEigrpVpnDataGroup": cEigrpVpnDataGroup,
       "cEigrpTrafficStatsGroup": cEigrpTrafficStatsGroup,
       "cEigrpInterfaceDataGroup": cEigrpInterfaceDataGroup,
       "cEigrpPeerDataGroup": cEigrpPeerDataGroup,
       "cEigrpTopoDataGroup": cEigrpTopoDataGroup,
       "cEigrpNotificationsGroup": cEigrpNotificationsGroup,
       "cEigrpNotificationsGroupSupR01": cEigrpNotificationsGroupSupR01,
       "cEigrpTopoDataGroupSupR01": cEigrpTopoDataGroupSupR01}
)
