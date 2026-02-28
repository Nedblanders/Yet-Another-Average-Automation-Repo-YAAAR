# SNMP MIB module (CISCO-QP-LBG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-QP-LBG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:59:24 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(ifDescr,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifDescr")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 MacAddress,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoQpLbgMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 824)
)
if mibBuilder.loadTexts:
    ciscoQpLbgMIB.setRevisions(
        ("2015-09-21 00:00",
         "2014-08-27 00:00")
    )
if mibBuilder.loadTexts:
    ciscoQpLbgMIB.setLastUpdated("201509210000Z")
if mibBuilder.loadTexts:
    ciscoQpLbgMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoQpLbgMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-rfgw10@cisco.com")
if mibBuilder.loadTexts:
    ciscoQpLbgMIB.setDescription("This MIB module represents the Qam-Partition (QP) and Load Balance Group (LBG) parameters in the headend and it is supported by an snmp agent. It defines objects for managing both QP and LBG.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoQpLbgNotifs_ObjectIdentity = ObjectIdentity
ciscoQpLbgNotifs = _CiscoQpLbgNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 0)
)
_CiscoQpLbgObjects_ObjectIdentity = ObjectIdentity
ciscoQpLbgObjects = _CiscoQpLbgObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1)
)
_CqlqamPartitionTable_Object = MibTable
cqlqamPartitionTable = _CqlqamPartitionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1)
)
if mibBuilder.loadTexts:
    cqlqamPartitionTable.setStatus("current")
if mibBuilder.loadTexts:
    cqlqamPartitionTable.setDescription("This table describes the various parameters of QP such as QP's state, protocol, management IP, server IP, server state, information related to qam and video routes.")
_CqlqamPartitionEntry_Object = MibTableRow
cqlqamPartitionEntry = _CqlqamPartitionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1)
)
cqlqamPartitionEntry.setIndexNames(
    (0, "CISCO-QP-LBG-MIB", "cqlqpIndex"),
)
if mibBuilder.loadTexts:
    cqlqamPartitionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cqlqamPartitionEntry.setDescription("Each entry corresponds to the configuration of a QP.")
_CqlqpIndex_Type = Unsigned32
_CqlqpIndex_Object = MibTableColumn
cqlqpIndex = _CqlqpIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 1),
    _CqlqpIndex_Type()
)
cqlqpIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cqlqpIndex.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpIndex.setDescription("Table Index. This index uniquely identifies the QP.")
_CqlqpId_Type = Unsigned32
_CqlqpId_Object = MibTableColumn
cqlqpId = _CqlqpId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 2),
    _CqlqpId_Type()
)
cqlqpId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpId.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpId.setDescription("This object specifies the QP Id.")


class _CqlqpMgmtIpAddrType_Type(InetAddressType):
    """Custom type cqlqpMgmtIpAddrType based on InetAddressType"""
    defaultValue = 1


_CqlqpMgmtIpAddrType_Type.__name__ = "InetAddressType"
_CqlqpMgmtIpAddrType_Object = MibTableColumn
cqlqpMgmtIpAddrType = _CqlqpMgmtIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 3),
    _CqlqpMgmtIpAddrType_Type()
)
cqlqpMgmtIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpMgmtIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpMgmtIpAddrType.setDescription("The type of the Management address as defined inetAddressType. The supported address types are IPv4 and IPv6.")
_CqlqpMgmtIp_Type = InetAddress
_CqlqpMgmtIp_Object = MibTableColumn
cqlqpMgmtIp = _CqlqpMgmtIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 4),
    _CqlqpMgmtIp_Type()
)
cqlqpMgmtIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpMgmtIp.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpMgmtIp.setDescription("This object specifies the Management IP address of a QP.")
_CqlqpServerIpAddrType_Type = InetAddressType
_CqlqpServerIpAddrType_Object = MibTableColumn
cqlqpServerIpAddrType = _CqlqpServerIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 5),
    _CqlqpServerIpAddrType_Type()
)
cqlqpServerIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpServerIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpServerIpAddrType.setDescription("The type of the Server address as defined inetAddressType. The supported address types are IPv4 and IPv6.")
_CqlqpServerIp_Type = InetAddress
_CqlqpServerIp_Object = MibTableColumn
cqlqpServerIp = _CqlqpServerIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 6),
    _CqlqpServerIp_Type()
)
cqlqpServerIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpServerIp.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpServerIp.setDescription("Server IP of the QP.")


class _CqlqpState_Type(Integer32):
    """Custom type cqlqpState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inactive", 1),
          ("init", 2),
          ("active", 3))
    )


_CqlqpState_Type.__name__ = "Integer32"
_CqlqpState_Object = MibTableColumn
cqlqpState = _CqlqpState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 7),
    _CqlqpState_Type()
)
cqlqpState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpState.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpState.setDescription("This object specifies the state of the QP. The following are the valid states. inactive(1) QP is in inactive state. init(2) QP is in init state. active(3) QP is in active state.")


class _CqlqpProtocol_Type(Integer32):
    """Custom type cqlqpProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("gqi", 1),
          ("ermi", 2))
    )


_CqlqpProtocol_Type.__name__ = "Integer32"
_CqlqpProtocol_Object = MibTableColumn
cqlqpProtocol = _CqlqpProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 8),
    _CqlqpProtocol_Type()
)
cqlqpProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpProtocol.setDescription("This object specifies the QP Protocol. Gqi(1) Ermi(2)")
_CqlqpKeepAliveTime_Type = Unsigned32
_CqlqpKeepAliveTime_Object = MibTableColumn
cqlqpKeepAliveTime = _CqlqpKeepAliveTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 9),
    _CqlqpKeepAliveTime_Type()
)
cqlqpKeepAliveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpKeepAliveTime.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpKeepAliveTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cqlqpKeepAliveTime.setDescription("This object specifies the keepalive timer in seconds for a QP.")


class _CqlqpServerState_Type(Integer32):
    """Custom type cqlqpServerState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disconnected", 1),
          ("connected", 2))
    )


_CqlqpServerState_Type.__name__ = "Integer32"
_CqlqpServerState_Object = MibTableColumn
cqlqpServerState = _CqlqpServerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 10),
    _CqlqpServerState_Type()
)
cqlqpServerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpServerState.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpServerState.setDescription("This object specifies the Server state of the QP. disconnected(1) Server is in disconnected state. connected(2) Server is in connected state.")
_CqlqpGqiMacAddr_Type = MacAddress
_CqlqpGqiMacAddr_Object = MibTableColumn
cqlqpGqiMacAddr = _CqlqpGqiMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 11),
    _CqlqpGqiMacAddr_Type()
)
cqlqpGqiMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpGqiMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpGqiMacAddr.setDescription("This object specifies the MAC address of a QP, applicable only for GQI Protocol.")
_CqlqpGqiResetInterval_Type = Unsigned32
_CqlqpGqiResetInterval_Object = MibTableColumn
cqlqpGqiResetInterval = _CqlqpGqiResetInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 12),
    _CqlqpGqiResetInterval_Type()
)
cqlqpGqiResetInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpGqiResetInterval.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpGqiResetInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cqlqpGqiResetInterval.setDescription("This object specifies Reset interval for a QP. It is applicable only for GQI protocol.")
_CqlqpNumQams_Type = Unsigned32
_CqlqpNumQams_Object = MibTableColumn
cqlqpNumQams = _CqlqpNumQams_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 13),
    _CqlqpNumQams_Type()
)
cqlqpNumQams.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpNumQams.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpNumQams.setDescription("The total number of qams associated with the QP.")
_CqlqpQamCarrrierList_Type = OctetString
_CqlqpQamCarrrierList_Object = MibTableColumn
cqlqpQamCarrrierList = _CqlqpQamCarrrierList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 14),
    _CqlqpQamCarrrierList_Type()
)
cqlqpQamCarrrierList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpQamCarrrierList.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpQamCarrrierList.setDescription("This object specifies the list of Qam carriers associated with the QP.")
_CqlqpNumRoutes_Type = Unsigned32
_CqlqpNumRoutes_Object = MibTableColumn
cqlqpNumRoutes = _CqlqpNumRoutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 15),
    _CqlqpNumRoutes_Type()
)
cqlqpNumRoutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpNumRoutes.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpNumRoutes.setDescription("The total number of routes associated with the QP.")
_CqlqpRouteDetails_Type = OctetString
_CqlqpRouteDetails_Object = MibTableColumn
cqlqpRouteDetails = _CqlqpRouteDetails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 16),
    _CqlqpRouteDetails_Type()
)
cqlqpRouteDetails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpRouteDetails.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpRouteDetails.setDescription("Route details of the QP. It includes the configured IP and also the highest and lowest UDP range.")
_CqlqpErmiErrpComponentName_Type = OctetString
_CqlqpErmiErrpComponentName_Object = MibTableColumn
cqlqpErmiErrpComponentName = _CqlqpErmiErrpComponentName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 17),
    _CqlqpErmiErrpComponentName_Type()
)
cqlqpErmiErrpComponentName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpErmiErrpComponentName.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpErmiErrpComponentName.setDescription("Component Name for the QP, applicable only for ERMI protocol.")
_CqlqpErmiErrpStreamingZone_Type = OctetString
_CqlqpErmiErrpStreamingZone_Object = MibTableColumn
cqlqpErmiErrpStreamingZone = _CqlqpErmiErrpStreamingZone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 18),
    _CqlqpErmiErrpStreamingZone_Type()
)
cqlqpErmiErrpStreamingZone.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpErmiErrpStreamingZone.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpErmiErrpStreamingZone.setDescription("Streaming zone for the QP, applicable only for ERMI protocol.")


class _CqlqpErmiErrpHoldTime_Type(Unsigned32):
    """Custom type cqlqpErmiErrpHoldTime based on Unsigned32"""
    defaultValue = 90


_CqlqpErmiErrpHoldTime_Type.__name__ = "Unsigned32"
_CqlqpErmiErrpHoldTime_Object = MibTableColumn
cqlqpErmiErrpHoldTime = _CqlqpErmiErrpHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 19),
    _CqlqpErmiErrpHoldTime_Type()
)
cqlqpErmiErrpHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpErmiErrpHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpErmiErrpHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cqlqpErmiErrpHoldTime.setDescription("Hold Time in seconds for the QP, applicable only for ERMI protocol.")


class _CqlqpErmiErrpConnnectTime_Type(Unsigned32):
    """Custom type cqlqpErmiErrpConnnectTime based on Unsigned32"""
    defaultValue = 10


_CqlqpErmiErrpConnnectTime_Type.__name__ = "Unsigned32"
_CqlqpErmiErrpConnnectTime_Object = MibTableColumn
cqlqpErmiErrpConnnectTime = _CqlqpErmiErrpConnnectTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 20),
    _CqlqpErmiErrpConnnectTime_Type()
)
cqlqpErmiErrpConnnectTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpErmiErrpConnnectTime.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpErmiErrpConnnectTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cqlqpErmiErrpConnnectTime.setDescription("Connect Time in seconds for the QP, applicable only for ERMI protocol.")


class _CqlqpErmiErrpConnectRetry_Type(Unsigned32):
    """Custom type cqlqpErmiErrpConnectRetry based on Unsigned32"""
    defaultValue = 0


_CqlqpErmiErrpConnectRetry_Type.__name__ = "Unsigned32"
_CqlqpErmiErrpConnectRetry_Object = MibTableColumn
cqlqpErmiErrpConnectRetry = _CqlqpErmiErrpConnectRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 21),
    _CqlqpErmiErrpConnectRetry_Type()
)
cqlqpErmiErrpConnectRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpErmiErrpConnectRetry.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpErmiErrpConnectRetry.setUnits("seconds")
if mibBuilder.loadTexts:
    cqlqpErmiErrpConnectRetry.setDescription("Connection retry in seconds for the QP. It is applicable only for ERMI protocol.")


class _CqlqpErmiRtspConnectTime_Type(Unsigned32):
    """Custom type cqlqpErmiRtspConnectTime based on Unsigned32"""
    defaultValue = 200


_CqlqpErmiRtspConnectTime_Type.__name__ = "Unsigned32"
_CqlqpErmiRtspConnectTime_Object = MibTableColumn
cqlqpErmiRtspConnectTime = _CqlqpErmiRtspConnectTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 22),
    _CqlqpErmiRtspConnectTime_Type()
)
cqlqpErmiRtspConnectTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpErmiRtspConnectTime.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpErmiRtspConnectTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cqlqpErmiRtspConnectTime.setDescription("Connect time in seconds for the QP. It is applicable only for ERMI protocol.")


class _CqlqpErmiRtspConnectRetry_Type(Unsigned32):
    """Custom type cqlqpErmiRtspConnectRetry based on Unsigned32"""
    defaultValue = 0


_CqlqpErmiRtspConnectRetry_Type.__name__ = "Unsigned32"
_CqlqpErmiRtspConnectRetry_Object = MibTableColumn
cqlqpErmiRtspConnectRetry = _CqlqpErmiRtspConnectRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 23),
    _CqlqpErmiRtspConnectRetry_Type()
)
cqlqpErmiRtspConnectRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpErmiRtspConnectRetry.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpErmiRtspConnectRetry.setUnits("seconds")
if mibBuilder.loadTexts:
    cqlqpErmiRtspConnectRetry.setDescription("Connect retry in seconds for the QP, applicable only for ERMI protocol.")


class _CqlqpErmiRtspKeepAliveTime_Type(Unsigned32):
    """Custom type cqlqpErmiRtspKeepAliveTime based on Unsigned32"""
    defaultValue = 300


_CqlqpErmiRtspKeepAliveTime_Type.__name__ = "Unsigned32"
_CqlqpErmiRtspKeepAliveTime_Object = MibTableColumn
cqlqpErmiRtspKeepAliveTime = _CqlqpErmiRtspKeepAliveTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 24),
    _CqlqpErmiRtspKeepAliveTime_Type()
)
cqlqpErmiRtspKeepAliveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpErmiRtspKeepAliveTime.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpErmiRtspKeepAliveTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cqlqpErmiRtspKeepAliveTime.setDescription("Connection timeout in seconds for the QP. It is applicable only for ERMI protocol.")


class _CqlqpErmiRtspSessionTimeout_Type(Unsigned32):
    """Custom type cqlqpErmiRtspSessionTimeout based on Unsigned32"""
    defaultValue = 10800


_CqlqpErmiRtspSessionTimeout_Type.__name__ = "Unsigned32"
_CqlqpErmiRtspSessionTimeout_Object = MibTableColumn
cqlqpErmiRtspSessionTimeout = _CqlqpErmiRtspSessionTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 25),
    _CqlqpErmiRtspSessionTimeout_Type()
)
cqlqpErmiRtspSessionTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpErmiRtspSessionTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpErmiRtspSessionTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cqlqpErmiRtspSessionTimeout.setDescription("Session Timeout in seconds for the QP. It is applicable only for ERMI protocol.")


class _CqlqpQamOversubscribedStatus_Type(TruthValue):
    """Custom type cqlqpQamOversubscribedStatus based on TruthValue"""
    defaultValue = 2


_CqlqpQamOversubscribedStatus_Type.__name__ = "TruthValue"
_CqlqpQamOversubscribedStatus_Object = MibTableColumn
cqlqpQamOversubscribedStatus = _CqlqpQamOversubscribedStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 26),
    _CqlqpQamOversubscribedStatus_Type()
)
cqlqpQamOversubscribedStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpQamOversubscribedStatus.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpQamOversubscribedStatus.setDescription("This object specifies oversubscription status of a Qam. The value 'True' indicates the Qam is oversubscribed. Otherwise the value 'False' is reported.")
_CqlqpServerIpList_Type = OctetString
_CqlqpServerIpList_Object = MibTableColumn
cqlqpServerIpList = _CqlqpServerIpList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 1, 1, 27),
    _CqlqpServerIpList_Type()
)
cqlqpServerIpList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqlqpServerIpList.setStatus("current")
if mibBuilder.loadTexts:
    cqlqpServerIpList.setDescription("List of Server IP's for the QP.")
_CqlloadBalanceGroupTable_Object = MibTable
cqlloadBalanceGroupTable = _CqlloadBalanceGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 2)
)
if mibBuilder.loadTexts:
    cqlloadBalanceGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cqlloadBalanceGroupTable.setDescription("This table describes the total bandwidth and the reserved bandwidth of QAM/IP based sessions.")
_CqlloadBalanceGroupEntry_Object = MibTableRow
cqlloadBalanceGroupEntry = _CqlloadBalanceGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 2, 1)
)
cqlloadBalanceGroupEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-QP-LBG-MIB", "cqllbgIndex"),
)
if mibBuilder.loadTexts:
    cqlloadBalanceGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cqlloadBalanceGroupEntry.setDescription("Each entry corresponds to the parameters of a LBG.")
_CqllbgIndex_Type = Unsigned32
_CqllbgIndex_Object = MibTableColumn
cqllbgIndex = _CqllbgIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 2, 1, 1),
    _CqllbgIndex_Type()
)
cqllbgIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cqllbgIndex.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgIndex.setDescription("This index is to identify the LBG group within the slot.")
_CqllbgTotalBandwidth_Type = Unsigned32
_CqllbgTotalBandwidth_Object = MibTableColumn
cqllbgTotalBandwidth = _CqllbgTotalBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 2, 1, 2),
    _CqllbgTotalBandwidth_Type()
)
cqllbgTotalBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgTotalBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgTotalBandwidth.setUnits("Kbps")
if mibBuilder.loadTexts:
    cqllbgTotalBandwidth.setDescription("This object specifies the total bandwidth in Kbps of a LBG.")
_CqllbgQamRsvBandwidth_Type = Unsigned32
_CqllbgQamRsvBandwidth_Object = MibTableColumn
cqllbgQamRsvBandwidth = _CqllbgQamRsvBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 2, 1, 3),
    _CqllbgQamRsvBandwidth_Type()
)
cqllbgQamRsvBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgQamRsvBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgQamRsvBandwidth.setUnits("Kbps")
if mibBuilder.loadTexts:
    cqllbgQamRsvBandwidth.setDescription("This object specifies the total reserved bandwidth in Kbps for depi sessions.")
_CqllbgIpRsvBandwidth_Type = Unsigned32
_CqllbgIpRsvBandwidth_Object = MibTableColumn
cqllbgIpRsvBandwidth = _CqllbgIpRsvBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 2, 1, 4),
    _CqllbgIpRsvBandwidth_Type()
)
cqllbgIpRsvBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgIpRsvBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgIpRsvBandwidth.setUnits("Kbps")
if mibBuilder.loadTexts:
    cqllbgIpRsvBandwidth.setDescription("This object specifies the total reserved bandwidth in Kbps for video sessions.")
_CqllbgAvailableBandwidth_Type = Unsigned32
_CqllbgAvailableBandwidth_Object = MibTableColumn
cqllbgAvailableBandwidth = _CqllbgAvailableBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 2, 1, 5),
    _CqllbgAvailableBandwidth_Type()
)
cqllbgAvailableBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgAvailableBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgAvailableBandwidth.setUnits("Kbps")
if mibBuilder.loadTexts:
    cqllbgAvailableBandwidth.setDescription("This object specifies the available bandwidth in Kbps. This may be calculated as (TotalBandwidth - (QamRsvBandwidth + IpRsvBandwith)).")
_CqllbgrouteTable_Object = MibTable
cqllbgrouteTable = _CqllbgrouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 3)
)
if mibBuilder.loadTexts:
    cqllbgrouteTable.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgrouteTable.setDescription("This table describes the route parameters such as QP id,destination ip, low and high udp range, reserved and allocated bandwidth.")
_CqllbgrouteEntry_Object = MibTableRow
cqllbgrouteEntry = _CqllbgrouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 3, 1)
)
cqllbgrouteEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-QP-LBG-MIB", "cqllbgRouteIndex"),
)
if mibBuilder.loadTexts:
    cqllbgrouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgrouteEntry.setDescription("Each entry corresponds to the parameters of a route.")
_CqllbgRouteIndex_Type = Unsigned32
_CqllbgRouteIndex_Object = MibTableColumn
cqllbgRouteIndex = _CqllbgRouteIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 3, 1, 1),
    _CqllbgRouteIndex_Type()
)
cqllbgRouteIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cqllbgRouteIndex.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgRouteIndex.setDescription("The table index. This is the index which uniquely identifies the route within the LBG group.")
_CqllbgQpId_Type = Unsigned32
_CqllbgQpId_Object = MibTableColumn
cqllbgQpId = _CqllbgQpId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 3, 1, 2),
    _CqllbgQpId_Type()
)
cqllbgQpId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgQpId.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgQpId.setDescription("This object specifies the QP ID. The range of the QP is between 1 and 50.")


class _CqllbgDstIpAddrType_Type(InetAddressType):
    """Custom type cqllbgDstIpAddrType based on InetAddressType"""
    defaultValue = 1


_CqllbgDstIpAddrType_Type.__name__ = "InetAddressType"
_CqllbgDstIpAddrType_Object = MibTableColumn
cqllbgDstIpAddrType = _CqllbgDstIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 3, 1, 3),
    _CqllbgDstIpAddrType_Type()
)
cqllbgDstIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgDstIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgDstIpAddrType.setDescription("The type of the destination address as defined inetAddressType. The supported address types are IPv4 and IPv6.")
_CqllbgDstIpAddr_Type = InetAddress
_CqllbgDstIpAddr_Object = MibTableColumn
cqllbgDstIpAddr = _CqllbgDstIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 3, 1, 4),
    _CqllbgDstIpAddr_Type()
)
cqllbgDstIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgDstIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgDstIpAddr.setDescription("Destination IP address of the route to which the incoming packets are routed to.")
_CqllbgUdpPortRangeMin_Type = Unsigned32
_CqllbgUdpPortRangeMin_Object = MibTableColumn
cqllbgUdpPortRangeMin = _CqllbgUdpPortRangeMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 3, 1, 5),
    _CqllbgUdpPortRangeMin_Type()
)
cqllbgUdpPortRangeMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgUdpPortRangeMin.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgUdpPortRangeMin.setDescription("The lowest UDP port of the UDP port range that can be used.")
_CqllbgUdpPortRangeMax_Type = Unsigned32
_CqllbgUdpPortRangeMax_Object = MibTableColumn
cqllbgUdpPortRangeMax = _CqllbgUdpPortRangeMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 3, 1, 6),
    _CqllbgUdpPortRangeMax_Type()
)
cqllbgUdpPortRangeMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgUdpPortRangeMax.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgUdpPortRangeMax.setDescription("The highest UDP port of the UDP port range that can be used.")
_CqllbgGqiIngressPort_Type = Unsigned32
_CqllbgGqiIngressPort_Object = MibTableColumn
cqllbgGqiIngressPort = _CqllbgGqiIngressPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 3, 1, 7),
    _CqllbgGqiIngressPort_Type()
)
cqllbgGqiIngressPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgGqiIngressPort.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgGqiIngressPort.setDescription("Ingress port of a QP, applicable only for GQI protocol.")
_CqllbgRsvBandwidth_Type = Unsigned32
_CqllbgRsvBandwidth_Object = MibTableColumn
cqllbgRsvBandwidth = _CqllbgRsvBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 3, 1, 8),
    _CqllbgRsvBandwidth_Type()
)
cqllbgRsvBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgRsvBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgRsvBandwidth.setUnits("Kbps")
if mibBuilder.loadTexts:
    cqllbgRsvBandwidth.setDescription("Reserved bandwidth is the total bitrate reserved on this route in Kbps.")
_CqllbgAllocatedBandwidth_Type = Unsigned32
_CqllbgAllocatedBandwidth_Object = MibTableColumn
cqllbgAllocatedBandwidth = _CqllbgAllocatedBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 3, 1, 9),
    _CqllbgAllocatedBandwidth_Type()
)
cqllbgAllocatedBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgAllocatedBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgAllocatedBandwidth.setUnits("Kbps")
if mibBuilder.loadTexts:
    cqllbgAllocatedBandwidth.setDescription("The total bandwidth being used by sessions using this route in Kbps.")
_CqllbgNumFlows_Type = Unsigned32
_CqllbgNumFlows_Object = MibTableColumn
cqllbgNumFlows = _CqllbgNumFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 3, 1, 10),
    _CqllbgNumFlows_Type()
)
cqllbgNumFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cqllbgNumFlows.setStatus("current")
if mibBuilder.loadTexts:
    cqllbgNumFlows.setDescription("Number of sessions currently use this route to forward this traffic in Kbps.")


class _CqlQpNotifyEnable_Type(TruthValue):
    """Custom type cqlQpNotifyEnable based on TruthValue"""
    defaultValue = 2


_CqlQpNotifyEnable_Type.__name__ = "TruthValue"
_CqlQpNotifyEnable_Object = MibScalar
cqlQpNotifyEnable = _CqlQpNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 4),
    _CqlQpNotifyEnable_Type()
)
cqlQpNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cqlQpNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    cqlQpNotifyEnable.setDescription("This object specifies whether the system generates cqlQpStateChange notifications. A false value will prevent cqlQpStateChange notifications from being generated by this system.")


class _CqlQamNotifyEnable_Type(TruthValue):
    """Custom type cqlQamNotifyEnable based on TruthValue"""
    defaultValue = 2


_CqlQamNotifyEnable_Type.__name__ = "TruthValue"
_CqlQamNotifyEnable_Object = MibScalar
cqlQamNotifyEnable = _CqlQamNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 5),
    _CqlQamNotifyEnable_Type()
)
cqlQamNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cqlQamNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    cqlQamNotifyEnable.setDescription("This object specifies whether the system generates cqlQamAdd or cqlQamDelete notifications. A false value will prevent cqlQamAdd or cqlQamDelete notifications from being generated by this system.")


class _CqlRouteNotifyEnable_Type(TruthValue):
    """Custom type cqlRouteNotifyEnable based on TruthValue"""
    defaultValue = 2


_CqlRouteNotifyEnable_Type.__name__ = "TruthValue"
_CqlRouteNotifyEnable_Object = MibScalar
cqlRouteNotifyEnable = _CqlRouteNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 6),
    _CqlRouteNotifyEnable_Type()
)
cqlRouteNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cqlRouteNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    cqlRouteNotifyEnable.setDescription("This object specifies whether the system produces cqlRouteAdd or cqlRouteDelete notifications. A false value will prevent cqlRouteAdd or cqlRouteDelete notifications from being generated by this system.")


class _CqlQamOverSubscribedEnable_Type(TruthValue):
    """Custom type cqlQamOverSubscribedEnable based on TruthValue"""
    defaultValue = 2


_CqlQamOverSubscribedEnable_Type.__name__ = "TruthValue"
_CqlQamOverSubscribedEnable_Object = MibScalar
cqlQamOverSubscribedEnable = _CqlQamOverSubscribedEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 1, 7),
    _CqlQamOverSubscribedEnable_Type()
)
cqlQamOverSubscribedEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cqlQamOverSubscribedEnable.setStatus("current")
if mibBuilder.loadTexts:
    cqlQamOverSubscribedEnable.setDescription("This object specifies whether the system produces cqlQamOverSubscribedAlert notifications. A false value will prevent cqlQamOverSubscribedAlert notifications from being generated by the system.")
_CiscoQpLbgConform_ObjectIdentity = ObjectIdentity
ciscoQpLbgConform = _CiscoQpLbgConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2)
)
_CiscoQpLbgCompliances_ObjectIdentity = ObjectIdentity
ciscoQpLbgCompliances = _CiscoQpLbgCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 1)
)
_CiscoQpLbgGroups_ObjectIdentity = ObjectIdentity
ciscoQpLbgGroups = _CiscoQpLbgGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 2)
)

# Managed Objects groups

cqlciscoQpObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 2, 3)
)
cqlciscoQpObjectGroup.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqlqpId"),
        ("CISCO-QP-LBG-MIB", "cqlqpMgmtIp"),
        ("CISCO-QP-LBG-MIB", "cqlqpState"),
        ("CISCO-QP-LBG-MIB", "cqlqpProtocol"),
        ("CISCO-QP-LBG-MIB", "cqlqpKeepAliveTime"),
        ("CISCO-QP-LBG-MIB", "cqlqpGqiResetInterval"),
        ("CISCO-QP-LBG-MIB", "cqlqpServerIp"),
        ("CISCO-QP-LBG-MIB", "cqlqpServerState"),
        ("CISCO-QP-LBG-MIB", "cqlqpGqiMacAddr"),
        ("CISCO-QP-LBG-MIB", "cqlqpNumQams"),
        ("CISCO-QP-LBG-MIB", "cqlqpQamCarrrierList"),
        ("CISCO-QP-LBG-MIB", "cqlqpNumRoutes"),
        ("CISCO-QP-LBG-MIB", "cqlqpRouteDetails"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiErrpComponentName"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiErrpStreamingZone"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiErrpConnectRetry"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiErrpConnnectTime"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiErrpHoldTime"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiRtspConnectRetry"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiRtspConnectTime"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiRtspKeepAliveTime"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiRtspSessionTimeout"),
        ("CISCO-QP-LBG-MIB", "cqlqpMgmtIpAddrType"),
        ("CISCO-QP-LBG-MIB", "cqlqpServerIpAddrType"))
)
if mibBuilder.loadTexts:
    cqlciscoQpObjectGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cqlciscoQpObjectGroup.setDescription("A collection of objects providing information about the QP parameters. cqlciscoQpObjectGroup object is superseded by cqlciscoQpObjectGroup1.")

cqlciscoLbgObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 2, 4)
)
cqlciscoLbgObjectGroup.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqllbgTotalBandwidth"),
        ("CISCO-QP-LBG-MIB", "cqllbgQamRsvBandwidth"),
        ("CISCO-QP-LBG-MIB", "cqllbgIpRsvBandwidth"),
        ("CISCO-QP-LBG-MIB", "cqllbgAvailableBandwidth"))
)
if mibBuilder.loadTexts:
    cqlciscoLbgObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cqlciscoLbgObjectGroup.setDescription("A collection of objects providing information about the LBG parameters.")

cqlciscoLbgRouteObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 2, 5)
)
cqlciscoLbgRouteObjectGroup.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqllbgQpId"),
        ("CISCO-QP-LBG-MIB", "cqllbgDstIpAddr"),
        ("CISCO-QP-LBG-MIB", "cqllbgUdpPortRangeMin"),
        ("CISCO-QP-LBG-MIB", "cqllbgUdpPortRangeMax"),
        ("CISCO-QP-LBG-MIB", "cqllbgGqiIngressPort"),
        ("CISCO-QP-LBG-MIB", "cqllbgAllocatedBandwidth"),
        ("CISCO-QP-LBG-MIB", "cqllbgRsvBandwidth"),
        ("CISCO-QP-LBG-MIB", "cqllbgNumFlows"),
        ("CISCO-QP-LBG-MIB", "cqllbgDstIpAddrType"))
)
if mibBuilder.loadTexts:
    cqlciscoLbgRouteObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cqlciscoLbgRouteObjectGroup.setDescription("A collection of objects providing information about the LBG route parameters.")

cqlciscoQpLbgNotifsControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 2, 6)
)
cqlciscoQpLbgNotifsControlGroup.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqlQpNotifyEnable"),
        ("CISCO-QP-LBG-MIB", "cqlQamNotifyEnable"),
        ("CISCO-QP-LBG-MIB", "cqlRouteNotifyEnable"))
)
if mibBuilder.loadTexts:
    cqlciscoQpLbgNotifsControlGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cqlciscoQpLbgNotifsControlGroup.setDescription("A collection of objects providing information about the notification enables. cqlciscoQpLbgNotifsControlGroup object is superseded by cqlciscoQpLbgNotifsControlGroup1.")

cqlciscoQpObjectGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 2, 8)
)
cqlciscoQpObjectGroup1.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqlqpId"),
        ("CISCO-QP-LBG-MIB", "cqlqpMgmtIpAddrType"),
        ("CISCO-QP-LBG-MIB", "cqlqpMgmtIp"),
        ("CISCO-QP-LBG-MIB", "cqlqpServerIpAddrType"),
        ("CISCO-QP-LBG-MIB", "cqlqpServerIp"),
        ("CISCO-QP-LBG-MIB", "cqlqpState"),
        ("CISCO-QP-LBG-MIB", "cqlqpProtocol"),
        ("CISCO-QP-LBG-MIB", "cqlqpKeepAliveTime"),
        ("CISCO-QP-LBG-MIB", "cqlqpServerState"),
        ("CISCO-QP-LBG-MIB", "cqlqpGqiMacAddr"),
        ("CISCO-QP-LBG-MIB", "cqlqpGqiResetInterval"),
        ("CISCO-QP-LBG-MIB", "cqlqpNumQams"),
        ("CISCO-QP-LBG-MIB", "cqlqpQamCarrrierList"),
        ("CISCO-QP-LBG-MIB", "cqlqpNumRoutes"),
        ("CISCO-QP-LBG-MIB", "cqlqpRouteDetails"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiErrpComponentName"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiErrpStreamingZone"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiErrpHoldTime"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiErrpConnnectTime"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiErrpConnectRetry"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiRtspConnectTime"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiRtspConnectRetry"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiRtspKeepAliveTime"),
        ("CISCO-QP-LBG-MIB", "cqlqpErmiRtspSessionTimeout"),
        ("CISCO-QP-LBG-MIB", "cqlqpQamOversubscribedStatus"),
        ("CISCO-QP-LBG-MIB", "cqlqpServerIpList"))
)
if mibBuilder.loadTexts:
    cqlciscoQpObjectGroup1.setStatus("current")
if mibBuilder.loadTexts:
    cqlciscoQpObjectGroup1.setDescription("A collection of objects providing information about the QP parameters.")

cqlciscoQpLbgNotifsControlGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 2, 9)
)
cqlciscoQpLbgNotifsControlGroup1.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqlQpNotifyEnable"),
        ("CISCO-QP-LBG-MIB", "cqlQamNotifyEnable"),
        ("CISCO-QP-LBG-MIB", "cqlRouteNotifyEnable"),
        ("CISCO-QP-LBG-MIB", "cqlQamOverSubscribedEnable"))
)
if mibBuilder.loadTexts:
    cqlciscoQpLbgNotifsControlGroup1.setStatus("current")
if mibBuilder.loadTexts:
    cqlciscoQpLbgNotifsControlGroup1.setDescription("A collection of objects providing information about the notification enables.")


# Notification objects

cqlQpStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 0, 1)
)
cqlQpStateChange.setObjects(
    ("CISCO-QP-LBG-MIB", "cqlqpState")
)
if mibBuilder.loadTexts:
    cqlQpStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cqlQpStateChange.setDescription("The device generates this notification when a QP state has changed and the value of cqlQpNotifyEnable is 'true'.")

cqlQamAdd = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 0, 2)
)
cqlQamAdd.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqlqpId"),
        ("IF-MIB", "ifDescr"))
)
if mibBuilder.loadTexts:
    cqlQamAdd.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cqlQamAdd.setDescription("The device generates this notification when a qam has been added to QP and the value of cqlQamNotifyEnable is 'true'.")

cqlQamDelete = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 0, 3)
)
cqlQamDelete.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqlqpId"),
        ("IF-MIB", "ifDescr"))
)
if mibBuilder.loadTexts:
    cqlQamDelete.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cqlQamDelete.setDescription("The device generates this notification when a qam has been deleted from QP and the value of cqlQamNotifyEnable is 'true'.")

cqlLbgRouteAdd = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 0, 4)
)
cqlLbgRouteAdd.setObjects(
    ("CISCO-QP-LBG-MIB", "cqlqpRouteDetails")
)
if mibBuilder.loadTexts:
    cqlLbgRouteAdd.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cqlLbgRouteAdd.setDescription("The device generates this notification when a route has been added to QP and the value of cqlRouteNotifyEnable is 'true'.")

cqlLbgRouteDelete = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 0, 5)
)
cqlLbgRouteDelete.setObjects(
    ("CISCO-QP-LBG-MIB", "cqlqpRouteDetails")
)
if mibBuilder.loadTexts:
    cqlLbgRouteDelete.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cqlLbgRouteDelete.setDescription("The device generates this notification when a route has been deleted from QP and the value of cqlRouteNotifyEnable is 'true'.")

cqlQamOverSubscribedAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 0, 6)
)
cqlQamOverSubscribedAlert.setObjects(
      *(("IF-MIB", "ifDescr"),
        ("CISCO-QP-LBG-MIB", "cqlqpQamOversubscribedStatus"))
)
if mibBuilder.loadTexts:
    cqlQamOverSubscribedAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cqlQamOverSubscribedAlert.setDescription("The device generates this notification when a qam has been oversubscribed or cleared. This will be enabled when the object cqlQamOverSubscribedEnable is set to 'true'.")


# Notifications groups

cqlciscoQpNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 2, 1)
)
cqlciscoQpNotifsGroup.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqlQpStateChange"),
        ("CISCO-QP-LBG-MIB", "cqlQamAdd"),
        ("CISCO-QP-LBG-MIB", "cqlQamDelete"))
)
if mibBuilder.loadTexts:
    cqlciscoQpNotifsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cqlciscoQpNotifsGroup.setDescription("A collection of QP notifications that may optionally be implemented. cqlciscoQpNotifsGroup object is superseded by cqlciscoQpNotifsGroup1.")

cqlciscoLbgNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 2, 2)
)
cqlciscoLbgNotifsGroup.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqlLbgRouteAdd"),
        ("CISCO-QP-LBG-MIB", "cqlLbgRouteDelete"))
)
if mibBuilder.loadTexts:
    cqlciscoLbgNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cqlciscoLbgNotifsGroup.setDescription("A collection of LBG notifications that may optionally be implemented.")

cqlciscoQpNotifsGroup1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 2, 7)
)
cqlciscoQpNotifsGroup1.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqlQpStateChange"),
        ("CISCO-QP-LBG-MIB", "cqlQamAdd"),
        ("CISCO-QP-LBG-MIB", "cqlQamDelete"),
        ("CISCO-QP-LBG-MIB", "cqlQamOverSubscribedAlert"))
)
if mibBuilder.loadTexts:
    cqlciscoQpNotifsGroup1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cqlciscoQpNotifsGroup1.setDescription("A collection of QP notifications that may optionally be implemented.")


# Agent capabilities


# Module compliance

cqlciscoQpLbgCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 1, 1)
)
cqlciscoQpLbgCompliance.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqlciscoLbgRouteObjectGroup"),
        ("CISCO-QP-LBG-MIB", "cqlciscoQpNotifsGroup"),
        ("CISCO-QP-LBG-MIB", "cqlciscoQpObjectGroup"),
        ("CISCO-QP-LBG-MIB", "cqlciscoQpLbgNotifsControlGroup"),
        ("CISCO-QP-LBG-MIB", "cqlciscoLbgNotifsGroup"),
        ("CISCO-QP-LBG-MIB", "cqlciscoLbgObjectGroup"))
)
if mibBuilder.loadTexts:
    cqlciscoQpLbgCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cqlciscoQpLbgCompliance.setDescription("These objects describe the support level for QP and LBG.")

cqlciscoQpLbgCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 824, 2, 1, 2)
)
cqlciscoQpLbgCompliance1.setObjects(
      *(("CISCO-QP-LBG-MIB", "cqlciscoLbgRouteObjectGroup"),
        ("CISCO-QP-LBG-MIB", "cqlciscoLbgNotifsGroup"),
        ("CISCO-QP-LBG-MIB", "cqlciscoLbgObjectGroup"),
        ("CISCO-QP-LBG-MIB", "cqlciscoQpNotifsGroup1"),
        ("CISCO-QP-LBG-MIB", "cqlciscoQpObjectGroup1"),
        ("CISCO-QP-LBG-MIB", "cqlciscoQpLbgNotifsControlGroup1"))
)
if mibBuilder.loadTexts:
    cqlciscoQpLbgCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cqlciscoQpLbgCompliance1.setDescription("These objects describe the support level for QP and LBG.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-QP-LBG-MIB",
    **{"ciscoQpLbgMIB": ciscoQpLbgMIB,
       "ciscoQpLbgNotifs": ciscoQpLbgNotifs,
       "cqlQpStateChange": cqlQpStateChange,
       "cqlQamAdd": cqlQamAdd,
       "cqlQamDelete": cqlQamDelete,
       "cqlLbgRouteAdd": cqlLbgRouteAdd,
       "cqlLbgRouteDelete": cqlLbgRouteDelete,
       "cqlQamOverSubscribedAlert": cqlQamOverSubscribedAlert,
       "ciscoQpLbgObjects": ciscoQpLbgObjects,
       "cqlqamPartitionTable": cqlqamPartitionTable,
       "cqlqamPartitionEntry": cqlqamPartitionEntry,
       "cqlqpIndex": cqlqpIndex,
       "cqlqpId": cqlqpId,
       "cqlqpMgmtIpAddrType": cqlqpMgmtIpAddrType,
       "cqlqpMgmtIp": cqlqpMgmtIp,
       "cqlqpServerIpAddrType": cqlqpServerIpAddrType,
       "cqlqpServerIp": cqlqpServerIp,
       "cqlqpState": cqlqpState,
       "cqlqpProtocol": cqlqpProtocol,
       "cqlqpKeepAliveTime": cqlqpKeepAliveTime,
       "cqlqpServerState": cqlqpServerState,
       "cqlqpGqiMacAddr": cqlqpGqiMacAddr,
       "cqlqpGqiResetInterval": cqlqpGqiResetInterval,
       "cqlqpNumQams": cqlqpNumQams,
       "cqlqpQamCarrrierList": cqlqpQamCarrrierList,
       "cqlqpNumRoutes": cqlqpNumRoutes,
       "cqlqpRouteDetails": cqlqpRouteDetails,
       "cqlqpErmiErrpComponentName": cqlqpErmiErrpComponentName,
       "cqlqpErmiErrpStreamingZone": cqlqpErmiErrpStreamingZone,
       "cqlqpErmiErrpHoldTime": cqlqpErmiErrpHoldTime,
       "cqlqpErmiErrpConnnectTime": cqlqpErmiErrpConnnectTime,
       "cqlqpErmiErrpConnectRetry": cqlqpErmiErrpConnectRetry,
       "cqlqpErmiRtspConnectTime": cqlqpErmiRtspConnectTime,
       "cqlqpErmiRtspConnectRetry": cqlqpErmiRtspConnectRetry,
       "cqlqpErmiRtspKeepAliveTime": cqlqpErmiRtspKeepAliveTime,
       "cqlqpErmiRtspSessionTimeout": cqlqpErmiRtspSessionTimeout,
       "cqlqpQamOversubscribedStatus": cqlqpQamOversubscribedStatus,
       "cqlqpServerIpList": cqlqpServerIpList,
       "cqlloadBalanceGroupTable": cqlloadBalanceGroupTable,
       "cqlloadBalanceGroupEntry": cqlloadBalanceGroupEntry,
       "cqllbgIndex": cqllbgIndex,
       "cqllbgTotalBandwidth": cqllbgTotalBandwidth,
       "cqllbgQamRsvBandwidth": cqllbgQamRsvBandwidth,
       "cqllbgIpRsvBandwidth": cqllbgIpRsvBandwidth,
       "cqllbgAvailableBandwidth": cqllbgAvailableBandwidth,
       "cqllbgrouteTable": cqllbgrouteTable,
       "cqllbgrouteEntry": cqllbgrouteEntry,
       "cqllbgRouteIndex": cqllbgRouteIndex,
       "cqllbgQpId": cqllbgQpId,
       "cqllbgDstIpAddrType": cqllbgDstIpAddrType,
       "cqllbgDstIpAddr": cqllbgDstIpAddr,
       "cqllbgUdpPortRangeMin": cqllbgUdpPortRangeMin,
       "cqllbgUdpPortRangeMax": cqllbgUdpPortRangeMax,
       "cqllbgGqiIngressPort": cqllbgGqiIngressPort,
       "cqllbgRsvBandwidth": cqllbgRsvBandwidth,
       "cqllbgAllocatedBandwidth": cqllbgAllocatedBandwidth,
       "cqllbgNumFlows": cqllbgNumFlows,
       "cqlQpNotifyEnable": cqlQpNotifyEnable,
       "cqlQamNotifyEnable": cqlQamNotifyEnable,
       "cqlRouteNotifyEnable": cqlRouteNotifyEnable,
       "cqlQamOverSubscribedEnable": cqlQamOverSubscribedEnable,
       "ciscoQpLbgConform": ciscoQpLbgConform,
       "ciscoQpLbgCompliances": ciscoQpLbgCompliances,
       "cqlciscoQpLbgCompliance": cqlciscoQpLbgCompliance,
       "cqlciscoQpLbgCompliance1": cqlciscoQpLbgCompliance1,
       "ciscoQpLbgGroups": ciscoQpLbgGroups,
       "cqlciscoQpNotifsGroup": cqlciscoQpNotifsGroup,
       "cqlciscoLbgNotifsGroup": cqlciscoLbgNotifsGroup,
       "cqlciscoQpObjectGroup": cqlciscoQpObjectGroup,
       "cqlciscoLbgObjectGroup": cqlciscoLbgObjectGroup,
       "cqlciscoLbgRouteObjectGroup": cqlciscoLbgRouteObjectGroup,
       "cqlciscoQpLbgNotifsControlGroup": cqlciscoQpLbgNotifsControlGroup,
       "cqlciscoQpNotifsGroup1": cqlciscoQpNotifsGroup1,
       "cqlciscoQpObjectGroup1": cqlciscoQpObjectGroup1,
       "cqlciscoQpLbgNotifsControlGroup1": cqlciscoQpLbgNotifsControlGroup1}
)
