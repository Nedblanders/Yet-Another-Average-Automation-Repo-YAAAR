# SNMP MIB module (CISCO-IPSLA-JITTER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IPSLA-JITTER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:38:16 2026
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

(IpSlaCodecType,) = mibBuilder.importSymbols(
    "CISCO-IPSLA-TC-MIB",
    "IpSlaCodecType")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoIpSlaJitterMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 635)
)
if mibBuilder.loadTexts:
    ciscoIpSlaJitterMIB.setRevisions(
        ("2007-07-24 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIpSlaJitterMIB.setLastUpdated("200707240000Z")
if mibBuilder.loadTexts:
    ciscoIpSlaJitterMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIpSlaJitterMIB.setContactInfo("Cisco Systems, Inc. Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553 NETS Email: cs-ipsla@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpSlaJitterMIB.setDescription("This MIB module defines templates for IP SLA operations of UDP Jitter and ICMP Jitter. The UDP Jitter operation is designed to measure the delay variance and packet loss in IP networks by generating synthetic UDP traffic. The ICMP Jitter operation provides capability to measure metrics such as RTT (Round Trip Time), jitter, packet loss, one-way latency by sending ICMP Timestamp stream to the destination devices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIpSlaJitterMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIpSlaJitterMIBNotifs = _CiscoIpSlaJitterMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 0)
)
_CiscoIpSlaJitterMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIpSlaJitterMIBObjects = _CiscoIpSlaJitterMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1)
)
_CipslaUdpJitterTmplTable_Object = MibTable
cipslaUdpJitterTmplTable = _CipslaUdpJitterTmplTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1)
)
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplTable.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplTable.setDescription("A table that contains UDP jitter template specific definitions.")
_CipslaUdpJitterTmplEntry_Object = MibTableRow
cipslaUdpJitterTmplEntry = _CipslaUdpJitterTmplEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1)
)
cipslaUdpJitterTmplEntry.setIndexNames(
    (0, "CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplName"),
)
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplEntry.setDescription("A row entry representing an IPSLA UDP jitter template.")


class _CipslaUdpJitterTmplName_Type(SnmpAdminString):
    """Custom type cipslaUdpJitterTmplName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CipslaUdpJitterTmplName_Type.__name__ = "SnmpAdminString"
_CipslaUdpJitterTmplName_Object = MibTableColumn
cipslaUdpJitterTmplName = _CipslaUdpJitterTmplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 1),
    _CipslaUdpJitterTmplName_Type()
)
cipslaUdpJitterTmplName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplName.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplName.setDescription("A string which specifies the UDP Jitter template name.")


class _CipslaUdpJitterTmplDescription_Type(SnmpAdminString):
    """Custom type cipslaUdpJitterTmplDescription based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CipslaUdpJitterTmplDescription_Type.__name__ = "SnmpAdminString"
_CipslaUdpJitterTmplDescription_Object = MibTableColumn
cipslaUdpJitterTmplDescription = _CipslaUdpJitterTmplDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 2),
    _CipslaUdpJitterTmplDescription_Type()
)
cipslaUdpJitterTmplDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplDescription.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplDescription.setDescription("A string which provides description of UDP Jitter template.")


class _CipslaUdpJitterTmplControlEnable_Type(TruthValue):
    """Custom type cipslaUdpJitterTmplControlEnable based on TruthValue"""
    defaultValue = 1


_CipslaUdpJitterTmplControlEnable_Type.__name__ = "TruthValue"
_CipslaUdpJitterTmplControlEnable_Object = MibTableColumn
cipslaUdpJitterTmplControlEnable = _CipslaUdpJitterTmplControlEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 3),
    _CipslaUdpJitterTmplControlEnable_Type()
)
cipslaUdpJitterTmplControlEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplControlEnable.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplControlEnable.setDescription("If this object is enabled, then the IP SLA application will send control messages to a responder, residing on the target router to respond to the data request packets being sent by the source router.")


class _CipslaUdpJitterTmplTimeOut_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplTimeOut based on Unsigned32"""
    defaultValue = 5000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 604800000),
    )


_CipslaUdpJitterTmplTimeOut_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplTimeOut_Object = MibTableColumn
cipslaUdpJitterTmplTimeOut = _CipslaUdpJitterTmplTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 4),
    _CipslaUdpJitterTmplTimeOut_Type()
)
cipslaUdpJitterTmplTimeOut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplTimeOut.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplTimeOut.setDescription("Specifies the duration to wait for a IP SLA operation completion. For connection oriented protocols, this may cause the connection to be closed by the operation. Once closed, it will be assumed that the connection reestablishment will be performed. To prevent unwanted closure of connections, be sure to set this value to a realistic connection timeout.")


class _CipslaUdpJitterTmplVerifyData_Type(TruthValue):
    """Custom type cipslaUdpJitterTmplVerifyData based on TruthValue"""
    defaultValue = 2


_CipslaUdpJitterTmplVerifyData_Type.__name__ = "TruthValue"
_CipslaUdpJitterTmplVerifyData_Object = MibTableColumn
cipslaUdpJitterTmplVerifyData = _CipslaUdpJitterTmplVerifyData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 5),
    _CipslaUdpJitterTmplVerifyData_Type()
)
cipslaUdpJitterTmplVerifyData.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplVerifyData.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplVerifyData.setDescription("When set to true, the resulting data in each IP SLA operation is compared with the expected data. This includes checking header information (if possible) and exact packet size.")
_CipslaUdpJitterTmplCodecType_Type = IpSlaCodecType
_CipslaUdpJitterTmplCodecType_Object = MibTableColumn
cipslaUdpJitterTmplCodecType = _CipslaUdpJitterTmplCodecType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 6),
    _CipslaUdpJitterTmplCodecType_Type()
)
cipslaUdpJitterTmplCodecType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplCodecType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplCodecType.setDescription("Specifies the codec type to be used with UDP jitter operation. If codec-type is configured the following parameters cannot be configured. cipslaUdpJitterReqDataSize cipslaUdpJitterInterval cipslaUdpJitterNumPkts")


class _CipslaUdpJitterTmplCodecInterval_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplCodecInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4, 60000),
    )


_CipslaUdpJitterTmplCodecInterval_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplCodecInterval_Object = MibTableColumn
cipslaUdpJitterTmplCodecInterval = _CipslaUdpJitterTmplCodecInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 7),
    _CipslaUdpJitterTmplCodecInterval_Type()
)
cipslaUdpJitterTmplCodecInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplCodecInterval.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplCodecInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplCodecInterval.setDescription("This field represents the inter-packet delay between packets and is in milliseconds. This object is applicable only to UDP jitter operation which uses codec type.")


class _CipslaUdpJitterTmplCodecPayload_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplCodecPayload based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16384),
    )


_CipslaUdpJitterTmplCodecPayload_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplCodecPayload_Object = MibTableColumn
cipslaUdpJitterTmplCodecPayload = _CipslaUdpJitterTmplCodecPayload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 8),
    _CipslaUdpJitterTmplCodecPayload_Type()
)
cipslaUdpJitterTmplCodecPayload.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplCodecPayload.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplCodecPayload.setUnits("octets")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplCodecPayload.setDescription("This object represents the number of octets that needs to be placed into the Data portion of the message. This value is used only for UDP jitter operation which uses codec type.")


class _CipslaUdpJitterTmplCodecNumPkts_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplCodecNumPkts based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60000),
    )


_CipslaUdpJitterTmplCodecNumPkts_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplCodecNumPkts_Object = MibTableColumn
cipslaUdpJitterTmplCodecNumPkts = _CipslaUdpJitterTmplCodecNumPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 9),
    _CipslaUdpJitterTmplCodecNumPkts_Type()
)
cipslaUdpJitterTmplCodecNumPkts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplCodecNumPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplCodecNumPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplCodecNumPkts.setDescription("This value represents the number of packets that need to be transmitted. This value is used only for UDP jitter operation which uses codec type.")


class _CipslaUdpJitterTmplInterval_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplInterval based on Unsigned32"""
    defaultValue = 20

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4, 60000),
    )


_CipslaUdpJitterTmplInterval_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplInterval_Object = MibTableColumn
cipslaUdpJitterTmplInterval = _CipslaUdpJitterTmplInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 10),
    _CipslaUdpJitterTmplInterval_Type()
)
cipslaUdpJitterTmplInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplInterval.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplInterval.setDescription("This value represents the inter-packet delay between packets and is in milliseconds.")


class _CipslaUdpJitterTmplNumPkts_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplNumPkts based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60000),
    )


_CipslaUdpJitterTmplNumPkts_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplNumPkts_Object = MibTableColumn
cipslaUdpJitterTmplNumPkts = _CipslaUdpJitterTmplNumPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 11),
    _CipslaUdpJitterTmplNumPkts_Type()
)
cipslaUdpJitterTmplNumPkts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplNumPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplNumPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplNumPkts.setDescription("This value represents the number of packets that need to be transmitted.")


class _CipslaUdpJitterTmplSrcAddrType_Type(InetAddressType):
    """Custom type cipslaUdpJitterTmplSrcAddrType based on InetAddressType"""
    defaultValue = 1


_CipslaUdpJitterTmplSrcAddrType_Type.__name__ = "InetAddressType"
_CipslaUdpJitterTmplSrcAddrType_Object = MibTableColumn
cipslaUdpJitterTmplSrcAddrType = _CipslaUdpJitterTmplSrcAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 12),
    _CipslaUdpJitterTmplSrcAddrType_Type()
)
cipslaUdpJitterTmplSrcAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplSrcAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplSrcAddrType.setDescription("An enumerated value which specifies the IP address type of the source. It must be used along with the cipslaUdpJitterTmplSrcAddr object.")
_CipslaUdpJitterTmplSrcAddr_Type = InetAddress
_CipslaUdpJitterTmplSrcAddr_Object = MibTableColumn
cipslaUdpJitterTmplSrcAddr = _CipslaUdpJitterTmplSrcAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 13),
    _CipslaUdpJitterTmplSrcAddr_Type()
)
cipslaUdpJitterTmplSrcAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplSrcAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplSrcAddr.setDescription("This field specifies the IP address of the source.")


class _CipslaUdpJitterTmplSrcPort_Type(InetPortNumber):
    """Custom type cipslaUdpJitterTmplSrcPort based on InetPortNumber"""
    defaultValue = 0


_CipslaUdpJitterTmplSrcPort_Type.__name__ = "InetPortNumber"
_CipslaUdpJitterTmplSrcPort_Object = MibTableColumn
cipslaUdpJitterTmplSrcPort = _CipslaUdpJitterTmplSrcPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 14),
    _CipslaUdpJitterTmplSrcPort_Type()
)
cipslaUdpJitterTmplSrcPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplSrcPort.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplSrcPort.setDescription("This object represents the source's port number. If this object is not specified, the application will get a port allocated by the system.")


class _CipslaUdpJitterTmplPrecision_Type(Integer32):
    """Custom type cipslaUdpJitterTmplPrecision based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("milliseconds", 1),
          ("microseconds", 2))
    )


_CipslaUdpJitterTmplPrecision_Type.__name__ = "Integer32"
_CipslaUdpJitterTmplPrecision_Object = MibTableColumn
cipslaUdpJitterTmplPrecision = _CipslaUdpJitterTmplPrecision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 15),
    _CipslaUdpJitterTmplPrecision_Type()
)
cipslaUdpJitterTmplPrecision.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplPrecision.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplPrecision.setDescription("This object specifies the accuracy of jitter statistics in rttMonJitterStatsTable that needs to be calculated. milliseconds(1) - The accuracy of stats will be of milliseconds. microseconds(2) - The accuracy of stats will be in microseconds.")


class _CipslaUdpJitterTmplReqDataSize_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplReqDataSize based on Unsigned32"""
    defaultValue = 32

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16, 65024),
    )


_CipslaUdpJitterTmplReqDataSize_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplReqDataSize_Object = MibTableColumn
cipslaUdpJitterTmplReqDataSize = _CipslaUdpJitterTmplReqDataSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 16),
    _CipslaUdpJitterTmplReqDataSize_Type()
)
cipslaUdpJitterTmplReqDataSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplReqDataSize.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplReqDataSize.setUnits("octets")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplReqDataSize.setDescription("This object represents the number of octets to be placed into the ARR Data portion of the request message, when using SNA protocols. For non-ARR protocols' IP SLA request/responses, this value represents the native payload size. REMEMBER: The ARR Header overhead is not included in this value.")


class _CipslaUdpJitterTmplPktPriority_Type(Integer32):
    """Custom type cipslaUdpJitterTmplPktPriority based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("high", 2))
    )


_CipslaUdpJitterTmplPktPriority_Type.__name__ = "Integer32"
_CipslaUdpJitterTmplPktPriority_Object = MibTableColumn
cipslaUdpJitterTmplPktPriority = _CipslaUdpJitterTmplPktPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 17),
    _CipslaUdpJitterTmplPktPriority_Type()
)
cipslaUdpJitterTmplPktPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplPktPriority.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplPktPriority.setDescription("This object specifies the priority that will be assigned to operation packet. normal(1) - The packet is of normal priority. high(2) - The packet is of high priority.")


class _CipslaUdpJitterTmplTOS_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplTOS based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CipslaUdpJitterTmplTOS_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplTOS_Object = MibTableColumn
cipslaUdpJitterTmplTOS = _CipslaUdpJitterTmplTOS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 18),
    _CipslaUdpJitterTmplTOS_Type()
)
cipslaUdpJitterTmplTOS.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplTOS.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplTOS.setReference("Refer to the following documents for TOS definition. RFC791/1349 for IPv4, IPv6, draft-ietf-diffserv-header-02.txt")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplTOS.setDescription("This object represents the type of service octet in an IP header.")


class _CipslaUdpJitterTmplVrfName_Type(SnmpAdminString):
    """Custom type cipslaUdpJitterTmplVrfName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CipslaUdpJitterTmplVrfName_Type.__name__ = "SnmpAdminString"
_CipslaUdpJitterTmplVrfName_Object = MibTableColumn
cipslaUdpJitterTmplVrfName = _CipslaUdpJitterTmplVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 19),
    _CipslaUdpJitterTmplVrfName_Type()
)
cipslaUdpJitterTmplVrfName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplVrfName.setDescription("This field is used to specify the VRF name in which the IP SLA operation will be used. For regular IP SLA operation this field should not be configured. The agent will use this field to identify the VPN routing table for this operation.")


class _CipslaUdpJitterTmplThreshold_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplThreshold based on Unsigned32"""
    defaultValue = 5000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CipslaUdpJitterTmplThreshold_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplThreshold_Object = MibTableColumn
cipslaUdpJitterTmplThreshold = _CipslaUdpJitterTmplThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 20),
    _CipslaUdpJitterTmplThreshold_Type()
)
cipslaUdpJitterTmplThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplThreshold.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplThreshold.setDescription("This object defines an administrative threshold limit. If the IP SLA operation time exceeds this limit, then one threshold crossing occurrence will be counted.")


class _CipslaUdpJitterTmplNTPTolAbs_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplNTPTolAbs based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000),
    )


_CipslaUdpJitterTmplNTPTolAbs_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplNTPTolAbs_Object = MibTableColumn
cipslaUdpJitterTmplNTPTolAbs = _CipslaUdpJitterTmplNTPTolAbs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 21),
    _CipslaUdpJitterTmplNTPTolAbs_Type()
)
cipslaUdpJitterTmplNTPTolAbs.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplNTPTolAbs.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplNTPTolAbs.setUnits("microseconds")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplNTPTolAbs.setDescription("This object specifies the total clock synchronization error on source and responder that is considered tolerable for oneway measurement when NTP is used as clock synchronization mechanism. The total clock synchronization error is sum of NTP offsets on source and responder. The value specified is microseconds. This value can be set only for UDP jitter operation with precision of microsecond.")


class _CipslaUdpJitterTmplNTPTolPct_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplNTPTolPct based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CipslaUdpJitterTmplNTPTolPct_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplNTPTolPct_Object = MibTableColumn
cipslaUdpJitterTmplNTPTolPct = _CipslaUdpJitterTmplNTPTolPct_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 22),
    _CipslaUdpJitterTmplNTPTolPct_Type()
)
cipslaUdpJitterTmplNTPTolPct.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplNTPTolPct.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplNTPTolPct.setDescription("This object specifies the total clock synchronization error on source and responder that is considered tolerable for oneway measurement when NTP is used as clock synchronization mechanism. The total clock synchronization error is sum of NTP offsets on source and responder. The value is expressed as the percentage of actual oneway latency that is measured. This value can be set only for UDP jitter operation with precision of microsecond.")


class _CipslaUdpJitterTmplNTPTolType_Type(Integer32):
    """Custom type cipslaUdpJitterTmplNTPTolType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("percent", 1),
          ("absolute", 2))
    )


_CipslaUdpJitterTmplNTPTolType_Type.__name__ = "Integer32"
_CipslaUdpJitterTmplNTPTolType_Object = MibTableColumn
cipslaUdpJitterTmplNTPTolType = _CipslaUdpJitterTmplNTPTolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 23),
    _CipslaUdpJitterTmplNTPTolType_Type()
)
cipslaUdpJitterTmplNTPTolType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplNTPTolType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplNTPTolType.setDescription("This object specifies whether the value specified for oneway NTP sync tolerance is absolute value or percent value. percent(1) - The value for oneway NTP sync tolerance is absolute value. absolute(2) - The value for oneway NTP sync tolerance is percent value.")


class _CipslaUdpJitterTmplIcpifFactor_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplIcpifFactor based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 20),
    )


_CipslaUdpJitterTmplIcpifFactor_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplIcpifFactor_Object = MibTableColumn
cipslaUdpJitterTmplIcpifFactor = _CipslaUdpJitterTmplIcpifFactor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 24),
    _CipslaUdpJitterTmplIcpifFactor_Type()
)
cipslaUdpJitterTmplIcpifFactor.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplIcpifFactor.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplIcpifFactor.setDescription("The advantage factor is dependant on the type of access and how the service is to be used. Conventional Wire-line 0 Mobility within Building 5 Mobility within geographic area 10 Access to hard-to-reach location 20 It is used when calculating the ICPIF value.")


class _CipslaUdpJitterTmplStatsHours_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplStatsHours based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 25),
    )


_CipslaUdpJitterTmplStatsHours_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplStatsHours_Object = MibTableColumn
cipslaUdpJitterTmplStatsHours = _CipslaUdpJitterTmplStatsHours_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 25),
    _CipslaUdpJitterTmplStatsHours_Type()
)
cipslaUdpJitterTmplStatsHours.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplStatsHours.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplStatsHours.setUnits("hours")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplStatsHours.setDescription("The maximum number of hours for which statistics are maintained. Specifically this is the number of hourly groups to keep before rolling over. The value of one is not advisable because the hourly group will close and immediately be deleted before the network management station will have the opportunity to retrieve the statistics. The value of zero will shut off data collection.")


class _CipslaUdpJitterTmplDistBuckets_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplDistBuckets based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CipslaUdpJitterTmplDistBuckets_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplDistBuckets_Object = MibTableColumn
cipslaUdpJitterTmplDistBuckets = _CipslaUdpJitterTmplDistBuckets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 26),
    _CipslaUdpJitterTmplDistBuckets_Type()
)
cipslaUdpJitterTmplDistBuckets.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplDistBuckets.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplDistBuckets.setDescription("The maximum number of statistical distribution buckets to accumulate. Since this index does not rollover, only the first cipslaUdpJitterTmplDistBuckets will be kept. The last bucket will contain all entries from its distribution interval start point to infinity.")


class _CipslaUdpJitterTmplDistInterval_Type(Unsigned32):
    """Custom type cipslaUdpJitterTmplDistInterval based on Unsigned32"""
    defaultValue = 20

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CipslaUdpJitterTmplDistInterval_Type.__name__ = "Unsigned32"
_CipslaUdpJitterTmplDistInterval_Object = MibTableColumn
cipslaUdpJitterTmplDistInterval = _CipslaUdpJitterTmplDistInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 27),
    _CipslaUdpJitterTmplDistInterval_Type()
)
cipslaUdpJitterTmplDistInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplDistInterval.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplDistInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplDistInterval.setDescription("The statistical distribution buckets interval. Distribution Bucket Example: cipslaUdpJitterTmplDistBuckets = 5 buckets cipslaUdpJitterTmplDistInterval = 10 milliseconds | Bucket 1 | Bucket 2 | Bucket 3 | Bucket 4 | Bucket 5 | | 0-9 ms | 10-19 ms | 20-29 ms | 30-39 ms | 40-Inf ms | Odd Example: cipslaUdpJitterTmplDistBuckets = 1 buckets cipslaUdpJitterTmplDistInterval = 10 milliseconds | Bucket 1 | | 0-Inf ms | Thus, this odd example shows that the value of cipslaUdpJitterTmplDistInterval does not apply when cipslaUdpJitterTmplDistBuckets is one.")


class _CipslaUdpJitterTmplStorageType_Type(StorageType):
    """Custom type cipslaUdpJitterTmplStorageType based on StorageType"""
    defaultValue = 3


_CipslaUdpJitterTmplStorageType_Type.__name__ = "StorageType"
_CipslaUdpJitterTmplStorageType_Object = MibTableColumn
cipslaUdpJitterTmplStorageType = _CipslaUdpJitterTmplStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 28),
    _CipslaUdpJitterTmplStorageType_Type()
)
cipslaUdpJitterTmplStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplStorageType.setDescription("The storage type of this conceptual row.")
_CipslaUdpJitterTmplRowStatus_Type = RowStatus
_CipslaUdpJitterTmplRowStatus_Object = MibTableColumn
cipslaUdpJitterTmplRowStatus = _CipslaUdpJitterTmplRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 1, 1, 30),
    _CipslaUdpJitterTmplRowStatus_Type()
)
cipslaUdpJitterTmplRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipslaUdpJitterTmplRowStatus.setDescription("The status of the conceptual UDP Jitter template control row. When the status is active, all the read-create objects in that row can be modified.")
_CipslaIcmpJitterTmplTable_Object = MibTable
cipslaIcmpJitterTmplTable = _CipslaIcmpJitterTmplTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2)
)
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplTable.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplTable.setDescription("A table that contains ICMP jitter template specific definitions.")
_CipslaIcmpJitterTmplEntry_Object = MibTableRow
cipslaIcmpJitterTmplEntry = _CipslaIcmpJitterTmplEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1)
)
cipslaIcmpJitterTmplEntry.setIndexNames(
    (0, "CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplName"),
)
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplEntry.setDescription("A row entry representing an IP SLA ICMP Jitter template.")


class _CipslaIcmpJitterTmplName_Type(SnmpAdminString):
    """Custom type cipslaIcmpJitterTmplName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CipslaIcmpJitterTmplName_Type.__name__ = "SnmpAdminString"
_CipslaIcmpJitterTmplName_Object = MibTableColumn
cipslaIcmpJitterTmplName = _CipslaIcmpJitterTmplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 1),
    _CipslaIcmpJitterTmplName_Type()
)
cipslaIcmpJitterTmplName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplName.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplName.setDescription("A string which specifies the ICMP jitter template name.")


class _CipslaIcmpJitterTmplDescription_Type(SnmpAdminString):
    """Custom type cipslaIcmpJitterTmplDescription based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CipslaIcmpJitterTmplDescription_Type.__name__ = "SnmpAdminString"
_CipslaIcmpJitterTmplDescription_Object = MibTableColumn
cipslaIcmpJitterTmplDescription = _CipslaIcmpJitterTmplDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 2),
    _CipslaIcmpJitterTmplDescription_Type()
)
cipslaIcmpJitterTmplDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplDescription.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplDescription.setDescription("A string which provides description of ICMP Jitter template.")


class _CipslaIcmpJitterTmplTimeOut_Type(Unsigned32):
    """Custom type cipslaIcmpJitterTmplTimeOut based on Unsigned32"""
    defaultValue = 5000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 604800000),
    )


_CipslaIcmpJitterTmplTimeOut_Type.__name__ = "Unsigned32"
_CipslaIcmpJitterTmplTimeOut_Object = MibTableColumn
cipslaIcmpJitterTmplTimeOut = _CipslaIcmpJitterTmplTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 3),
    _CipslaIcmpJitterTmplTimeOut_Type()
)
cipslaIcmpJitterTmplTimeOut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplTimeOut.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplTimeOut.setDescription("Specifies the duration to wait for a IP SLA operation completion. For connection oriented protocols, this may cause the connection to be closed by the operation. Once closed, it will be assumed that the connection reestablishment will be performed. To prevent unwanted closure of connections, be sure to set this value to a realistic connection timeout.")


class _CipslaIcmpJitterTmplVerifyData_Type(TruthValue):
    """Custom type cipslaIcmpJitterTmplVerifyData based on TruthValue"""
    defaultValue = 2


_CipslaIcmpJitterTmplVerifyData_Type.__name__ = "TruthValue"
_CipslaIcmpJitterTmplVerifyData_Object = MibTableColumn
cipslaIcmpJitterTmplVerifyData = _CipslaIcmpJitterTmplVerifyData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 4),
    _CipslaIcmpJitterTmplVerifyData_Type()
)
cipslaIcmpJitterTmplVerifyData.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplVerifyData.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplVerifyData.setDescription("When set to true, the resulting data in each IP SLA operation is compared with the expected data. This includes checking header information (if possible) and exact packet size.")


class _CipslaIcmpJitterTmplNumPkts_Type(Unsigned32):
    """Custom type cipslaIcmpJitterTmplNumPkts based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60000),
    )


_CipslaIcmpJitterTmplNumPkts_Type.__name__ = "Unsigned32"
_CipslaIcmpJitterTmplNumPkts_Object = MibTableColumn
cipslaIcmpJitterTmplNumPkts = _CipslaIcmpJitterTmplNumPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 5),
    _CipslaIcmpJitterTmplNumPkts_Type()
)
cipslaIcmpJitterTmplNumPkts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplNumPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplNumPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplNumPkts.setDescription("This value represents the number of packets that need to be transmitted.")


class _CipslaIcmpJitterTmplInterval_Type(Unsigned32):
    """Custom type cipslaIcmpJitterTmplInterval based on Unsigned32"""
    defaultValue = 20

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4, 60000),
    )


_CipslaIcmpJitterTmplInterval_Type.__name__ = "Unsigned32"
_CipslaIcmpJitterTmplInterval_Object = MibTableColumn
cipslaIcmpJitterTmplInterval = _CipslaIcmpJitterTmplInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 6),
    _CipslaIcmpJitterTmplInterval_Type()
)
cipslaIcmpJitterTmplInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplInterval.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplInterval.setDescription("This value represents the inter-packet delay between packets and is in milliseconds.")


class _CipslaIcmpJitterTmplSrcAddrType_Type(InetAddressType):
    """Custom type cipslaIcmpJitterTmplSrcAddrType based on InetAddressType"""
    defaultValue = 1


_CipslaIcmpJitterTmplSrcAddrType_Type.__name__ = "InetAddressType"
_CipslaIcmpJitterTmplSrcAddrType_Object = MibTableColumn
cipslaIcmpJitterTmplSrcAddrType = _CipslaIcmpJitterTmplSrcAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 7),
    _CipslaIcmpJitterTmplSrcAddrType_Type()
)
cipslaIcmpJitterTmplSrcAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplSrcAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplSrcAddrType.setDescription("An enumerated value which specifies the IP address type of the source. It must be used along with the cipslaIcmpJitterTmplSrcAddr object.")
_CipslaIcmpJitterTmplSrcAddr_Type = InetAddress
_CipslaIcmpJitterTmplSrcAddr_Object = MibTableColumn
cipslaIcmpJitterTmplSrcAddr = _CipslaIcmpJitterTmplSrcAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 8),
    _CipslaIcmpJitterTmplSrcAddr_Type()
)
cipslaIcmpJitterTmplSrcAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplSrcAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplSrcAddr.setDescription("A string which specifies the IP address of the source.")


class _CipslaIcmpJitterTmplTOS_Type(Unsigned32):
    """Custom type cipslaIcmpJitterTmplTOS based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CipslaIcmpJitterTmplTOS_Type.__name__ = "Unsigned32"
_CipslaIcmpJitterTmplTOS_Object = MibTableColumn
cipslaIcmpJitterTmplTOS = _CipslaIcmpJitterTmplTOS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 9),
    _CipslaIcmpJitterTmplTOS_Type()
)
cipslaIcmpJitterTmplTOS.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplTOS.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplTOS.setReference("Refer to the following documents for TOS definition. RFC791/1349 for IPv4, IPv6, draft-ietf-diffserv-header-02.txt")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplTOS.setDescription("This object represents the type of service octet in an IP header.")


class _CipslaIcmpJitterTmplVrfName_Type(SnmpAdminString):
    """Custom type cipslaIcmpJitterTmplVrfName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CipslaIcmpJitterTmplVrfName_Type.__name__ = "SnmpAdminString"
_CipslaIcmpJitterTmplVrfName_Object = MibTableColumn
cipslaIcmpJitterTmplVrfName = _CipslaIcmpJitterTmplVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 10),
    _CipslaIcmpJitterTmplVrfName_Type()
)
cipslaIcmpJitterTmplVrfName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplVrfName.setDescription("This field is used to specify the VRF name in which the IP SLA operation will be used. For regular IP SLA operation this field should not be configured. The agent will use this field to identify the VPN routing Table for this operation.")


class _CipslaIcmpJitterTmplThreshold_Type(Unsigned32):
    """Custom type cipslaIcmpJitterTmplThreshold based on Unsigned32"""
    defaultValue = 5000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CipslaIcmpJitterTmplThreshold_Type.__name__ = "Unsigned32"
_CipslaIcmpJitterTmplThreshold_Object = MibTableColumn
cipslaIcmpJitterTmplThreshold = _CipslaIcmpJitterTmplThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 11),
    _CipslaIcmpJitterTmplThreshold_Type()
)
cipslaIcmpJitterTmplThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplThreshold.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplThreshold.setDescription("This object defines an administrative threshold limit. If the IP SLA operation time exceeds this limit, then one threshold crossing occurrence will be counted.")


class _CipslaIcmpJitterTmplStatsHours_Type(Unsigned32):
    """Custom type cipslaIcmpJitterTmplStatsHours based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 25),
    )


_CipslaIcmpJitterTmplStatsHours_Type.__name__ = "Unsigned32"
_CipslaIcmpJitterTmplStatsHours_Object = MibTableColumn
cipslaIcmpJitterTmplStatsHours = _CipslaIcmpJitterTmplStatsHours_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 12),
    _CipslaIcmpJitterTmplStatsHours_Type()
)
cipslaIcmpJitterTmplStatsHours.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplStatsHours.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplStatsHours.setUnits("hours")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplStatsHours.setDescription("The maximum number of hourss for which statistics are maintained. Specifically this is the number of hourly groups to keep before rolling over. The value of one is not advisable because the hourly group will close and immediately be deleted before the network management station will have the opportunity to retrieve the statistics. The value of zero will shut off data collection.")


class _CipslaIcmpJitterTmplDistBuckets_Type(Unsigned32):
    """Custom type cipslaIcmpJitterTmplDistBuckets based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CipslaIcmpJitterTmplDistBuckets_Type.__name__ = "Unsigned32"
_CipslaIcmpJitterTmplDistBuckets_Object = MibTableColumn
cipslaIcmpJitterTmplDistBuckets = _CipslaIcmpJitterTmplDistBuckets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 13),
    _CipslaIcmpJitterTmplDistBuckets_Type()
)
cipslaIcmpJitterTmplDistBuckets.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplDistBuckets.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplDistBuckets.setDescription("The maximum number of statistical distribution buckets to accumulate. Since this index does not rollover, only the first cipslaIcmpJitterTmplDistBuckets will be kept. The last bucket will contain all entries from its distribution interval start point to infinity.")


class _CipslaIcmpJitterTmplDistInterval_Type(Unsigned32):
    """Custom type cipslaIcmpJitterTmplDistInterval based on Unsigned32"""
    defaultValue = 20

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CipslaIcmpJitterTmplDistInterval_Type.__name__ = "Unsigned32"
_CipslaIcmpJitterTmplDistInterval_Object = MibTableColumn
cipslaIcmpJitterTmplDistInterval = _CipslaIcmpJitterTmplDistInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 14),
    _CipslaIcmpJitterTmplDistInterval_Type()
)
cipslaIcmpJitterTmplDistInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplDistInterval.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplDistInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplDistInterval.setDescription("The statistical distribution buckets interval. Distribution Bucket Example: cipslaIcmpJitterTmplDistBuckets = 5 buckets cipslaIcmpJitterTmplDistInterval = 10 milliseconds | Bucket 1 | Bucket 2 | Bucket 3 | Bucket 4 | Bucket 5 | | 0-9 ms | 10-19 ms | 20-29 ms | 30-39 ms | 40-Inf ms | Odd Example: cipslaIcmpJitterTmplDistBuckets = 1 buckets cipslaIcmpJitterTmplDistInterval = 10 milliseconds | Bucket 1 | | 0-Inf ms | Thus, this odd example shows that the value of cipslaIcmpJitterTmplDistInterval does not apply when cipslaIcmpJitterTmplDistBuckets is one.")


class _CipslaIcmpJitterTmplStorageType_Type(StorageType):
    """Custom type cipslaIcmpJitterTmplStorageType based on StorageType"""
    defaultValue = 3


_CipslaIcmpJitterTmplStorageType_Type.__name__ = "StorageType"
_CipslaIcmpJitterTmplStorageType_Object = MibTableColumn
cipslaIcmpJitterTmplStorageType = _CipslaIcmpJitterTmplStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 15),
    _CipslaIcmpJitterTmplStorageType_Type()
)
cipslaIcmpJitterTmplStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplStorageType.setDescription("The storage type of this conceptual row.")
_CipslaIcmpJitterTmplRowStatus_Type = RowStatus
_CipslaIcmpJitterTmplRowStatus_Object = MibTableColumn
cipslaIcmpJitterTmplRowStatus = _CipslaIcmpJitterTmplRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 1, 2, 1, 16),
    _CipslaIcmpJitterTmplRowStatus_Type()
)
cipslaIcmpJitterTmplRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipslaIcmpJitterTmplRowStatus.setDescription("The status of the conceptual ICMP jitter template control row. When the status is active, all the read-create objects in that row can be modified.")
_CiscoIpSlaJitterMIBConform_ObjectIdentity = ObjectIdentity
ciscoIpSlaJitterMIBConform = _CiscoIpSlaJitterMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 2)
)
_CiscoIpSlaJitterMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIpSlaJitterMIBCompliances = _CiscoIpSlaJitterMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 2, 1)
)
_CiscoIpSlaJitterMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIpSlaJitterMIBGroups = _CiscoIpSlaJitterMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 2, 2)
)

# Managed Objects groups

ciscoIpSlaUdpJitterTmplGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 2, 2, 1)
)
ciscoIpSlaUdpJitterTmplGroup.setObjects(
      *(("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplDescription"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplControlEnable"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplTimeOut"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplVerifyData"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplCodecType"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplCodecInterval"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplCodecPayload"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplCodecNumPkts"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplInterval"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplNumPkts"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplSrcAddrType"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplSrcAddr"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplSrcPort"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplPrecision"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplReqDataSize"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplPktPriority"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplTOS"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplVrfName"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplThreshold"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplNTPTolAbs"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplNTPTolPct"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplNTPTolType"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplIcpifFactor"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplStatsHours"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplDistBuckets"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplDistInterval"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplStorageType"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaUdpJitterTmplRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoIpSlaUdpJitterTmplGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpSlaUdpJitterTmplGroup.setDescription("A collection of objects related to UDP Jitter Template.")

ciscoIpSlaIcmpJitterTmplGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 2, 2, 2)
)
ciscoIpSlaIcmpJitterTmplGroup.setObjects(
      *(("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplDescription"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplTimeOut"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplVerifyData"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplNumPkts"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplInterval"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplSrcAddrType"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplSrcAddr"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplTOS"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplVrfName"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplThreshold"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplStatsHours"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplDistBuckets"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplDistInterval"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplStorageType"),
        ("CISCO-IPSLA-JITTER-MIB", "cipslaIcmpJitterTmplRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoIpSlaIcmpJitterTmplGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpSlaIcmpJitterTmplGroup.setDescription("A collection of objects related to ICMP Jitter Template.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoIpSlaJitterMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 635, 2, 1, 1)
)
ciscoIpSlaJitterMIBCompliance.setObjects(
      *(("CISCO-IPSLA-JITTER-MIB", "ciscoIpSlaUdpJitterTmplGroup"),
        ("CISCO-IPSLA-JITTER-MIB", "ciscoIpSlaIcmpJitterTmplGroup"))
)
if mibBuilder.loadTexts:
    ciscoIpSlaJitterMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpSlaJitterMIBCompliance.setDescription("The compliance statement for IP SLA (1) UDP Jitter Template (2) ICMP Jitter Template")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IPSLA-JITTER-MIB",
    **{"ciscoIpSlaJitterMIB": ciscoIpSlaJitterMIB,
       "ciscoIpSlaJitterMIBNotifs": ciscoIpSlaJitterMIBNotifs,
       "ciscoIpSlaJitterMIBObjects": ciscoIpSlaJitterMIBObjects,
       "cipslaUdpJitterTmplTable": cipslaUdpJitterTmplTable,
       "cipslaUdpJitterTmplEntry": cipslaUdpJitterTmplEntry,
       "cipslaUdpJitterTmplName": cipslaUdpJitterTmplName,
       "cipslaUdpJitterTmplDescription": cipslaUdpJitterTmplDescription,
       "cipslaUdpJitterTmplControlEnable": cipslaUdpJitterTmplControlEnable,
       "cipslaUdpJitterTmplTimeOut": cipslaUdpJitterTmplTimeOut,
       "cipslaUdpJitterTmplVerifyData": cipslaUdpJitterTmplVerifyData,
       "cipslaUdpJitterTmplCodecType": cipslaUdpJitterTmplCodecType,
       "cipslaUdpJitterTmplCodecInterval": cipslaUdpJitterTmplCodecInterval,
       "cipslaUdpJitterTmplCodecPayload": cipslaUdpJitterTmplCodecPayload,
       "cipslaUdpJitterTmplCodecNumPkts": cipslaUdpJitterTmplCodecNumPkts,
       "cipslaUdpJitterTmplInterval": cipslaUdpJitterTmplInterval,
       "cipslaUdpJitterTmplNumPkts": cipslaUdpJitterTmplNumPkts,
       "cipslaUdpJitterTmplSrcAddrType": cipslaUdpJitterTmplSrcAddrType,
       "cipslaUdpJitterTmplSrcAddr": cipslaUdpJitterTmplSrcAddr,
       "cipslaUdpJitterTmplSrcPort": cipslaUdpJitterTmplSrcPort,
       "cipslaUdpJitterTmplPrecision": cipslaUdpJitterTmplPrecision,
       "cipslaUdpJitterTmplReqDataSize": cipslaUdpJitterTmplReqDataSize,
       "cipslaUdpJitterTmplPktPriority": cipslaUdpJitterTmplPktPriority,
       "cipslaUdpJitterTmplTOS": cipslaUdpJitterTmplTOS,
       "cipslaUdpJitterTmplVrfName": cipslaUdpJitterTmplVrfName,
       "cipslaUdpJitterTmplThreshold": cipslaUdpJitterTmplThreshold,
       "cipslaUdpJitterTmplNTPTolAbs": cipslaUdpJitterTmplNTPTolAbs,
       "cipslaUdpJitterTmplNTPTolPct": cipslaUdpJitterTmplNTPTolPct,
       "cipslaUdpJitterTmplNTPTolType": cipslaUdpJitterTmplNTPTolType,
       "cipslaUdpJitterTmplIcpifFactor": cipslaUdpJitterTmplIcpifFactor,
       "cipslaUdpJitterTmplStatsHours": cipslaUdpJitterTmplStatsHours,
       "cipslaUdpJitterTmplDistBuckets": cipslaUdpJitterTmplDistBuckets,
       "cipslaUdpJitterTmplDistInterval": cipslaUdpJitterTmplDistInterval,
       "cipslaUdpJitterTmplStorageType": cipslaUdpJitterTmplStorageType,
       "cipslaUdpJitterTmplRowStatus": cipslaUdpJitterTmplRowStatus,
       "cipslaIcmpJitterTmplTable": cipslaIcmpJitterTmplTable,
       "cipslaIcmpJitterTmplEntry": cipslaIcmpJitterTmplEntry,
       "cipslaIcmpJitterTmplName": cipslaIcmpJitterTmplName,
       "cipslaIcmpJitterTmplDescription": cipslaIcmpJitterTmplDescription,
       "cipslaIcmpJitterTmplTimeOut": cipslaIcmpJitterTmplTimeOut,
       "cipslaIcmpJitterTmplVerifyData": cipslaIcmpJitterTmplVerifyData,
       "cipslaIcmpJitterTmplNumPkts": cipslaIcmpJitterTmplNumPkts,
       "cipslaIcmpJitterTmplInterval": cipslaIcmpJitterTmplInterval,
       "cipslaIcmpJitterTmplSrcAddrType": cipslaIcmpJitterTmplSrcAddrType,
       "cipslaIcmpJitterTmplSrcAddr": cipslaIcmpJitterTmplSrcAddr,
       "cipslaIcmpJitterTmplTOS": cipslaIcmpJitterTmplTOS,
       "cipslaIcmpJitterTmplVrfName": cipslaIcmpJitterTmplVrfName,
       "cipslaIcmpJitterTmplThreshold": cipslaIcmpJitterTmplThreshold,
       "cipslaIcmpJitterTmplStatsHours": cipslaIcmpJitterTmplStatsHours,
       "cipslaIcmpJitterTmplDistBuckets": cipslaIcmpJitterTmplDistBuckets,
       "cipslaIcmpJitterTmplDistInterval": cipslaIcmpJitterTmplDistInterval,
       "cipslaIcmpJitterTmplStorageType": cipslaIcmpJitterTmplStorageType,
       "cipslaIcmpJitterTmplRowStatus": cipslaIcmpJitterTmplRowStatus,
       "ciscoIpSlaJitterMIBConform": ciscoIpSlaJitterMIBConform,
       "ciscoIpSlaJitterMIBCompliances": ciscoIpSlaJitterMIBCompliances,
       "ciscoIpSlaJitterMIBCompliance": ciscoIpSlaJitterMIBCompliance,
       "ciscoIpSlaJitterMIBGroups": ciscoIpSlaJitterMIBGroups,
       "ciscoIpSlaUdpJitterTmplGroup": ciscoIpSlaUdpJitterTmplGroup,
       "ciscoIpSlaIcmpJitterTmplGroup": ciscoIpSlaIcmpJitterTmplGroup}
)
