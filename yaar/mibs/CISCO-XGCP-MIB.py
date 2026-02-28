# SNMP MIB module (CISCO-XGCP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-XGCP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:23:06 2026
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

(CCallControlProfileIndexOrZero,
 cmgwIndex) = mibBuilder.importSymbols(
    "CISCO-MEDIA-GATEWAY-MIB",
    "CCallControlProfileIndexOrZero",
    "cmgwIndex")

(CMgcGroupIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-MGC-MIB",
    "CMgcGroupIndexOrZero")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoPort,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoPort")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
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

ciscoXgcpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 318)
)
if mibBuilder.loadTexts:
    ciscoXgcpMIB.setRevisions(
        ("2006-02-21 00:00",
         "2005-12-21 00:00",
         "2005-08-24 00:00",
         "2005-08-09 00:00",
         "2005-03-07 00:00",
         "2004-11-15 00:00",
         "2004-08-30 00:00",
         "2004-05-14 00:00",
         "2003-02-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoXgcpMIB.setLastUpdated("200602210000Z")
if mibBuilder.loadTexts:
    ciscoXgcpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoXgcpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice-gateway@cisco.com")
if mibBuilder.loadTexts:
    ciscoXgcpMIB.setDescription("This MIB is an enhancement for existing XGCP-MIB. xGCP is a set of protocols, for example SGCP (Simple Gateway Control Protocol) and MGCP (Media Gateway Control Protocol), which are designed as a control protocol within a distributed system that appears to the outside as a single VoIP/VoATM gateway. This system is composed of a call agent (or MGC, Media Gateway Controller) and of a set of 'media gateways' that perform the conversion of media signals between circuits and packets. In the xGCP model, the gateways focus on the audio signal translation function, while the call agent handles the signaling and call processing functions. Examples of Gateway Control Protocols are: * Simple Gateway Control Protocol (SGCP) * Media Gateway Control Protocol (MGCP) xGCP assumes a connection model where the basic constructs are: Endpoints : sources or sinks of data that could be physical or virtual. Connections : an association between two or more endpoints with the purpose of transmitting data between these endpoints. Once this association is established for both endpoints, data transfer between these endpoints can take place. Connections are grouped in calls. One or more connections can belong to one call. Connections and calls are set up at the initiative of one or several call agents. Terminologies used: AAL : ATM Adaptation Layer AUCX : Audit Connection Command used by the MGC to find out the status of a given gateway connection. AUEP : Audit Endpoint Command used by the MGC to find out the status of a given endpoint. CCAPI : Call Control Application Program Interface. CID : Channel Identifier CRCX : Connection Command from a MGC to request the gateway MG : Media Gateway MGC : Media Gateway Controller DLCX : Delete Command. This command can be initiated by either the MGC or gateway. GSM : Global System for Mobile Communications GW : Gateway. HP : Hairpin MDCX : Modify Connection Command from a MGC to request the gateway NSE : Negative Stuffing Event NTFY : A Notify Command sent from a gateway to a MGC in response to a RQNT command. PSTN : Public Switched Telephone Network RQNT : Request To Nofity Command from a MGC to request the gateway to provide a notification for configuration changes. RSIP : Restart in Progress Command. This command can be initiated by either the MGC or gateway. SPRT : Simple Packet Relay Transport SSE : Silicon Switching Engine TDM : Time Division Multiplexing TGW : Target Gateway TWC : Three Way Calling VCCI : Virtual Circuit Connection Identifier VMG : Virtual Media Gateway. It is a logical representation of a module (or a set of modules) that has MG functionality. There could be multiple VMGs in a device. VoAAL2 : Voice over AAL2")


# Types definitions


# TEXTUAL-CONVENTIONS



class CXgcpRetryMethod(TextualConvention, Integer32):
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
        *(("neverResetTimer", 1),
          ("resetTimerForNewMgc", 2),
          ("resetTimerForNewAddr", 3),
          ("resetTimerForEndpoint", 4))
    )

    if mibBuilder.loadTexts:
        description = "Method of resetting retry timer in XGCP. When media gateway re-try to communication to a call agent, the timeout for each re-try is doubled. Example: re-try time is 3 initial timeout is 2 (any unit) maximum possible retry time is 256 MGC group has 2 MGC and each MGC has two IP address timeout for neverResetTimer will be as: MGC 1 IP11: 2 4 8 MGC 1 IP12: 16 32 64 MGC 2 IP21: 128 256 512 MGC 1 IP22: 1024 2048 4096 timeout for resetTimerForNewMgc will be as: MGC 1 IP11: 2 4 8 MGC 1 IP12: 16 32 64 MGC 2 IP21: 2 4 8 MGC 1 IP22: 16 32 64 timeout for resetTimerForNewAddr will be as: MGC 1 IP11: 2 4 8 MGC 1 IP12: 2 4 8 MGC 2 IP21: 2 4 8 MGC 1 IP22: 2 4 8 timeout for resetTimerForEndpoint will be as: MGC 1 IP11: 2 4 8 MGC 1 IP12: 16 32 64 MGC 2 IP21: 128 256 256 MGC 1 IP22: 256 256 256 "


class CXgcpCallEvent(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21)
        )
    )
    namedValues = NamedValues(
        *(("ack", 0),
          ("createConn", 1),
          ("deleteConn", 2),
          ("modifyConn", 3),
          ("notifyReq", 4),
          ("alert", 5),
          ("callConnect", 6),
          ("confReady", 7),
          ("confDestroy", 8),
          ("callDisconnect", 9),
          ("callProceed", 10),
          ("offHook", 11),
          ("onHook", 12),
          ("mediaEvent", 13),
          ("intEven", 14),
          ("dissocConf", 15),
          ("assocConf", 16),
          ("modifyDone", 17),
          ("voiceModeDone", 18),
          ("nse", 19),
          ("callHandoff", 20),
          ("babblerAuditResp", 21))
    )

    if mibBuilder.loadTexts:
        description = "Represents possible Gateway Control Protocol Call Events. ack - Acknowledgement msg createConn - Create connection msg deleteConn - Delete connection msg modifyConn - Modify connection msg notifyReq - Notify request msg alert - CCAPI alert event callConnect - CCAPI call connect event confReady - CCAPI conference ready confDestroy - CCAPI conference destroyed callDisconnect - CCAPI call disconnect callProceed - CCAPI call proceeding offHook - CCAPI off-hook/call setup ind onHook - CCAPI on-hook/call disconnected mediaEvent - Media Events intEven - Internal Events dissocConf - Dissociate Conf assocConf - Associate Conf modifyDone - CCAPI Call modify done event voiceModeDone - Voice Cut-thru has happened nse - CCAPI NSE events callHandoff - Handoff Call to some other app babblerAuditResp - CCAPI babbler audit response "


# MIB Managed Objects in the order of their OIDs

_CXgcpNotifications_ObjectIdentity = ObjectIdentity
cXgcpNotifications = _CXgcpNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 0)
)
_CXgcpObjects_ObjectIdentity = ObjectIdentity
cXgcpObjects = _CXgcpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1)
)
_CXgcpMgcCfg_ObjectIdentity = ObjectIdentity
cXgcpMgcCfg = _CXgcpMgcCfg_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 1)
)
_CXgcpMgcConfigTable_Object = MibTable
cXgcpMgcConfigTable = _CXgcpMgcConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cXgcpMgcConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMgcConfigTable.setDescription("This is a table which is used to provision a MGC or MGC group for a MG. Each entry corresponds to a MGC or a MGC group for a single MG. ")
_CXgcpMgcConfigEntry_Object = MibTableRow
cXgcpMgcConfigEntry = _CXgcpMgcConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 1, 1, 1)
)
cXgcpMgcConfigEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
)
if mibBuilder.loadTexts:
    cXgcpMgcConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMgcConfigEntry.setDescription("Each row corresponds to a MGC or a group of MGCs for a media gateway.")


class _CXgcpMgcConfigMgcGrpNum_Type(CMgcGroupIndexOrZero):
    """Custom type cXgcpMgcConfigMgcGrpNum based on CMgcGroupIndexOrZero"""
    defaultValue = 0


_CXgcpMgcConfigMgcGrpNum_Type.__name__ = "CMgcGroupIndexOrZero"
_CXgcpMgcConfigMgcGrpNum_Object = MibTableColumn
cXgcpMgcConfigMgcGrpNum = _CXgcpMgcConfigMgcGrpNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 1, 1, 1, 1),
    _CXgcpMgcConfigMgcGrpNum_Type()
)
cXgcpMgcConfigMgcGrpNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMgcConfigMgcGrpNum.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMgcConfigMgcGrpNum.setDescription("This object specifies which MGC Redundant Group will be used in XGCP. The value of this object refers to the object cMgcGrpIndex from MGC Redundant Group Table, cMgcGrpParamTable. There are two conditions to associate a MGC group: 1. At least one MGC is associated with the MGC group 2. At least one protocol is associated with the MGC group If the value of the object is non-zero, it means the media gateway has a MGC Redundant Group. In the call setup, the parameters of call agents within the MGC Redundant Group will be sequentially tried according to its preference. This object cXgcpMgcConfigMgcGrpNum and object cXgcpMgcConfigAddress are mutually exclusive. The object cXgcpMgcConfigAddress can be set only when the object cXgcpMgcConfigMgcGrpNum is equal to 0. If the value of the object is 0, which means there is no MGC Redundant Group associated with the media gateway. It has only one call agent (in media gateway level) to communicate with. This call agent is indicated by cXgcpMgcConfigAddress and will be used in call setup (if call set-up on media gateway level). ")


class _CXgcpMgcConfigAddrType_Type(InetAddressType):
    """Custom type cXgcpMgcConfigAddrType based on InetAddressType"""
    defaultValue = 1


_CXgcpMgcConfigAddrType_Type.__name__ = "InetAddressType"
_CXgcpMgcConfigAddrType_Object = MibTableColumn
cXgcpMgcConfigAddrType = _CXgcpMgcConfigAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 1, 1, 1, 2),
    _CXgcpMgcConfigAddrType_Type()
)
cXgcpMgcConfigAddrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMgcConfigAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMgcConfigAddrType.setDescription("This object specifies the address type of the MGC (object cXgcpMgcConfigAddress), either ipv4 or ipv6.")


class _CXgcpMgcConfigAddress_Type(InetAddress):
    """Custom type cXgcpMgcConfigAddress based on InetAddress"""
    defaultHexValue = "00000000"


_CXgcpMgcConfigAddress_Type.__name__ = "InetAddress"
_CXgcpMgcConfigAddress_Object = MibTableColumn
cXgcpMgcConfigAddress = _CXgcpMgcConfigAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 1, 1, 1, 3),
    _CXgcpMgcConfigAddress_Type()
)
cXgcpMgcConfigAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMgcConfigAddress.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMgcConfigAddress.setDescription("This object specifies the address of the MGC the gateway used to communicate with in call setup. This object cXgcpMgcConfigAddress and object cXgcpMgcConfigMgcGrpNum are mutually exclusive. The object cXgcpMgcConfigAddress can be set only when the object cXgcpMgcConfigMgcGrpNum is equal to 0. Otherwise, the SET will be rejected with error. ")


class _CXgcpMgcConfigProtocolIndex_Type(Integer32):
    """Custom type cXgcpMgcConfigProtocolIndex based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CXgcpMgcConfigProtocolIndex_Type.__name__ = "Integer32"
_CXgcpMgcConfigProtocolIndex_Object = MibTableColumn
cXgcpMgcConfigProtocolIndex = _CXgcpMgcConfigProtocolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 1, 1, 1, 4),
    _CXgcpMgcConfigProtocolIndex_Type()
)
cXgcpMgcConfigProtocolIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMgcConfigProtocolIndex.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMgcConfigProtocolIndex.setDescription("This object specifies which protocol that the MG should use to communicate with the MGC when it try to set up the call. The value of this object is the same as the value of object cMediaGwProtocolIndex from protocol table (cMediaGwProtocolTable). If the value of cXgcpMgcConfigMgcGrpNum is non-zero, this object will be ignored because the protocol will be determined by the MGC group. The initial value is 1, means the system should have at least one default protocol between the gateway and the MGC created in the cMeidaGwProtocolTable when the system is initialized. ")


class _CXgcpMgcConfigGatewayUdpPort_Type(CiscoPort):
    """Custom type cXgcpMgcConfigGatewayUdpPort based on CiscoPort"""
    defaultValue = 2427


_CXgcpMgcConfigGatewayUdpPort_Type.__name__ = "CiscoPort"
_CXgcpMgcConfigGatewayUdpPort_Object = MibTableColumn
cXgcpMgcConfigGatewayUdpPort = _CXgcpMgcConfigGatewayUdpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 1, 1, 1, 5),
    _CXgcpMgcConfigGatewayUdpPort_Type()
)
cXgcpMgcConfigGatewayUdpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpMgcConfigGatewayUdpPort.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMgcConfigGatewayUdpPort.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : Section 3.6 Transmission over UDP ")
if mibBuilder.loadTexts:
    cXgcpMgcConfigGatewayUdpPort.setDescription("The UDP port of the MG which is used to communicate with call agent in MGCP.")
_CXgcpMediaGw_ObjectIdentity = ObjectIdentity
cXgcpMediaGw = _CXgcpMediaGw_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2)
)
_CXgcpMediaGwTable_Object = MibTable
cXgcpMediaGwTable = _CXgcpMediaGwTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cXgcpMediaGwTable.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwTable.setDescription("This table is used to provision xGCP configuration in a MG.")
_CXgcpMediaGwEntry_Object = MibTableRow
cXgcpMediaGwEntry = _CXgcpMediaGwEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1)
)
cXgcpMediaGwEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
)
if mibBuilder.loadTexts:
    cXgcpMediaGwEntry.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwEntry.setDescription("Each entry represents the xGCP attributes for a media gateway. An entry is created when the system detects the XGCP stack at system start-up. Accordingly, the existing entry shall be deleted when the system can't locate the XGCP stack at system start-up.")


class _CXgcpMediaGwRequestTimeOut_Type(Integer32):
    """Custom type cXgcpMediaGwRequestTimeOut based on Integer32"""
    defaultValue = 500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CXgcpMediaGwRequestTimeOut_Type.__name__ = "Integer32"
_CXgcpMediaGwRequestTimeOut_Object = MibTableColumn
cXgcpMediaGwRequestTimeOut = _CXgcpMediaGwRequestTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 1),
    _CXgcpMediaGwRequestTimeOut_Type()
)
cXgcpMediaGwRequestTimeOut.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwRequestTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwRequestTimeOut.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cXgcpMediaGwRequestTimeOut.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : Section 3.6.3 Computing retransmission timers")
if mibBuilder.loadTexts:
    cXgcpMediaGwRequestTimeOut.setDescription("The request timeout is the period that the XGCP protocol waits before retransmitting an unacknowledged message. It is the responsibility of the requesting entity to provide suitable timeouts for all outstanding commands, and to retry commands when timeouts exceeded. ")


class _CXgcpMediaGwRequestRetries_Type(Integer32):
    """Custom type cXgcpMediaGwRequestRetries based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CXgcpMediaGwRequestRetries_Type.__name__ = "Integer32"
_CXgcpMediaGwRequestRetries_Object = MibTableColumn
cXgcpMediaGwRequestRetries = _CXgcpMediaGwRequestRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 2),
    _CXgcpMediaGwRequestRetries_Type()
)
cXgcpMediaGwRequestRetries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwRequestRetries.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwRequestRetries.setUnits("times")
if mibBuilder.loadTexts:
    cXgcpMediaGwRequestRetries.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : Section 2.1.4 Names of Call Agents and other entities")
if mibBuilder.loadTexts:
    cXgcpMediaGwRequestRetries.setDescription("This object specifies the number of retries for a request that exceeds timeout without acknowledge before it tries to connect to another MGC.")
_CXgcpMediaGwRequestRetryMethod_Type = CXgcpRetryMethod
_CXgcpMediaGwRequestRetryMethod_Object = MibTableColumn
cXgcpMediaGwRequestRetryMethod = _CXgcpMediaGwRequestRetryMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 3),
    _CXgcpMediaGwRequestRetryMethod_Type()
)
cXgcpMediaGwRequestRetryMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwRequestRetryMethod.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwRequestRetryMethod.setDescription("This object specifies command retry method.")


class _CXgcpMediaGwMaxExpTimeout_Type(Integer32):
    """Custom type cXgcpMediaGwMaxExpTimeout based on Integer32"""
    defaultValue = 4000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60000),
    )


_CXgcpMediaGwMaxExpTimeout_Type.__name__ = "Integer32"
_CXgcpMediaGwMaxExpTimeout_Object = MibTableColumn
cXgcpMediaGwMaxExpTimeout = _CXgcpMediaGwMaxExpTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 4),
    _CXgcpMediaGwMaxExpTimeout_Type()
)
cXgcpMediaGwMaxExpTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwMaxExpTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwMaxExpTimeout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cXgcpMediaGwMaxExpTimeout.setDescription("This object specifies the maximum timeout for exponential command retry by the media gateway.")


class _CXgcpMediaGwRestartMwd_Type(Integer32):
    """Custom type cXgcpMediaGwRestartMwd based on Integer32"""
    defaultValue = 3000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 600000),
    )


_CXgcpMediaGwRestartMwd_Type.__name__ = "Integer32"
_CXgcpMediaGwRestartMwd_Object = MibTableColumn
cXgcpMediaGwRestartMwd = _CXgcpMediaGwRestartMwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 5),
    _CXgcpMediaGwRestartMwd_Type()
)
cXgcpMediaGwRestartMwd.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwRestartMwd.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwRestartMwd.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cXgcpMediaGwRestartMwd.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : Section 4.3.4 Fighting the restart avalanche")
if mibBuilder.loadTexts:
    cXgcpMediaGwRestartMwd.setDescription("The maximum waiting delay (MWD) timeout value is used for the media gateway to send the first Restart In Progress to the MGC. When a gateway is powered on, it should initiate a restart timer to a random value, uniformly distributed between 0 and a maximum waiting delay (MWD). The gateway should send the first RSIP message when the timer expires. The initial value of this object is chosen in an implementation-dependent manner by the MGCP functionality based on the call volume of the system. ")


class _CXgcpMediaGwRestartDelay_Type(Integer32):
    """Custom type cXgcpMediaGwRestartDelay based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 600),
    )


_CXgcpMediaGwRestartDelay_Type.__name__ = "Integer32"
_CXgcpMediaGwRestartDelay_Object = MibTableColumn
cXgcpMediaGwRestartDelay = _CXgcpMediaGwRestartDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 6),
    _CXgcpMediaGwRestartDelay_Type()
)
cXgcpMediaGwRestartDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwRestartDelay.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwRestartDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    cXgcpMediaGwRestartDelay.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : Section 4.3.4 Fighting the restart avalanche")
if mibBuilder.loadTexts:
    cXgcpMediaGwRestartDelay.setDescription("This object specifies the Restart Delay Timeout for the restart process for a gateway to send out RestartInProgress when it is powered on or been reset. The purpose of setting the Restart Delay timer before sending the RestartInProgress notification to the media gateway controller is to avoid the network congestion during the critical period of service restoration. ")


class _CXgcpMediaGwDefaultPackage_Type(Integer32):
    """Custom type cXgcpMediaGwDefaultPackage based on Integer32"""
    defaultValue = 2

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
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31)
        )
    )
    namedValues = NamedValues(
        *(("packageDC", 1),
          ("packageG", 2),
          ("packageD", 3),
          ("packageM", 4),
          ("packageT", 5),
          ("packageL", 6),
          ("packageH", 7),
          ("packageR", 8),
          ("packageN", 9),
          ("packageA", 10),
          ("packageS", 11),
          ("packageATM", 12),
          ("packageMS", 13),
          ("packageDT", 14),
          ("packageMO", 15),
          ("packageRES", 16),
          ("packageSASDI", 17),
          ("packageIT", 18),
          ("packageMT", 19),
          ("packageB", 20),
          ("packageSST", 21),
          ("packageMDR", 22),
          ("packageFXR", 23),
          ("packageBA", 24),
          ("packageMD", 25),
          ("packageNAS", 26),
          ("packageMDSTE", 27),
          ("packagePRE", 28),
          ("packageLCS", 29),
          ("packageSRTP", 30),
          ("packageFM", 31))
    )


_CXgcpMediaGwDefaultPackage_Type.__name__ = "Integer32"
_CXgcpMediaGwDefaultPackage_Object = MibTableColumn
cXgcpMediaGwDefaultPackage = _CXgcpMediaGwDefaultPackage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 7),
    _CXgcpMediaGwDefaultPackage_Type()
)
cXgcpMediaGwDefaultPackage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwDefaultPackage.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwDefaultPackage.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : 6.1. Basic packages")
if mibBuilder.loadTexts:
    cXgcpMediaGwDefaultPackage.setDescription("This object represents the default capability package supported in the gateway. packageDC ( 1) - Don't Care package packageG ( 2) - Generic package packageD ( 3) - DTMF package packageM ( 4) - MF package packageT ( 5) - Trunk package packageL ( 6) - Line package packageH ( 7) - Handset package packageR ( 8) - RTP package packageN ( 9) - NAS package packageA (l0) - Announcement Server package packageS (11) - Script package packageATM (12) - ATM package packageMS (13) - MF CAS package packageDT (14) - DTMF CAS package packageMO (15) - MO package packageRES (16) - RES package packageSASDI(17) - ASDI package (S) NCS packageIT (18) - IT package (S) TGCP packageMT (19) - MT package packageB (20) - B package packageSST (21) - SST package packageMDR (22) - MDR package packageFXR (23) - FAX package packageBA (24) - Bulk Audit package packageMD (25) - MD package packageNAS (26) - Network Access Server package packageMDSTE(27) - Modem relay Secure Telephone Equipment package packagePRE (28) - PRE package packageLCS (29) - MGCP Line Control Signaling package packageSRTP (30) - Secure RTP package packageFM (31) - Media Format Package ")


class _CXgcpMediaGwSupportedPackages_Type(Bits):
    """Custom type cXgcpMediaGwSupportedPackages based on Bits"""
    namedValues = NamedValues(
        *(("notFound", 0),
          ("packageDC", 1),
          ("packageG", 2),
          ("packageD", 3),
          ("packageM", 4),
          ("packageT", 5),
          ("packageL", 6),
          ("packageH", 7),
          ("packageR", 8),
          ("packageN", 9),
          ("packageA", 10),
          ("packageS", 11),
          ("packageATM", 12),
          ("packageMS", 13),
          ("packageDT", 14),
          ("packageMO", 15),
          ("packageRES", 16),
          ("packageSASDI", 17),
          ("packageIT", 18),
          ("packageMT", 19),
          ("packageB", 20),
          ("packageSST", 21),
          ("packageMDR", 22),
          ("packageFXR", 23),
          ("packageBA", 24),
          ("packageMD", 25),
          ("packageNAS", 26),
          ("packageMDSTE", 27),
          ("packagePRE", 28),
          ("packageLCS", 29),
          ("packageSRTP", 30),
          ("packageFM", 31))
    )

_CXgcpMediaGwSupportedPackages_Type.__name__ = "Bits"
_CXgcpMediaGwSupportedPackages_Object = MibTableColumn
cXgcpMediaGwSupportedPackages = _CXgcpMediaGwSupportedPackages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 8),
    _CXgcpMediaGwSupportedPackages_Type()
)
cXgcpMediaGwSupportedPackages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpMediaGwSupportedPackages.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwSupportedPackages.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : 6.1. Basic packages ")
if mibBuilder.loadTexts:
    cXgcpMediaGwSupportedPackages.setDescription("This object represents the bit map of MGCP supported packages. Bit 0 - Not Found Bit 1 - Package DC (Don't care package) Bit 2 - Package G (Generic package) Bit 3 - Package D (DTMF package) Bit 4 - Package M (MF package) Bit 5 - Package T (Trunk package) Bit 6 - Package L (Line package) Bit 7 - Package H (Handset package) Bit 8 - Package R (RTP package) Bit 9 - Package N (NAS package) Bit 10 - Package A (Announcement Server package) Bit 11 - Package S (Script package) Bit 12 - Package ATM (ATM package) Bit 13 - Package MS (MF CAS package) Bit 14 - Package DT (DTMF CAS package) Bit 15 - Package MO (MO package) Bit 16 - Package RES (RES package) Bit 17 - Package S_ASDI (ASDI package (S) NCS) Bit 18 - Package IT (IT package (S) TGCP) Bit 19 - Package MT (MT package) Bit 20 - Package B (B package) Bit 21 - Package SST (SST package) Bit 22 - Package MDR (MDR package) Bit 23 - Package FXR (FAX package) Bit 24 - Package BA (Bulk Audit package) Bit 25 - Package MD (MD package) Bit 26 - Package NAS (Network Access Server package) Bit 27 - Package MDSTE (Modem relay Secure Telephone Equipment package) Bit 28 - Package PRE (PRE package) Bit 29 - Package LCS (MGCP Line Control Signaling package) Bit 33 - Package SRTP (Secure RTP package) Bit 31 - Package FM (Media Format Package) The value 0 means there is no supported packages. ")


class _CXgcpMediaGwSimpleSdpEnabled_Type(TruthValue):
    """Custom type cXgcpMediaGwSimpleSdpEnabled based on TruthValue"""
    defaultValue = 2


_CXgcpMediaGwSimpleSdpEnabled_Type.__name__ = "TruthValue"
_CXgcpMediaGwSimpleSdpEnabled_Object = MibTableColumn
cXgcpMediaGwSimpleSdpEnabled = _CXgcpMediaGwSimpleSdpEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 9),
    _CXgcpMediaGwSimpleSdpEnabled_Type()
)
cXgcpMediaGwSimpleSdpEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwSimpleSdpEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwSimpleSdpEnabled.setDescription("This object is used to enable/disable building of s, t, o lines in SDP message. where o field indicates the owner/creator and session identifier s field indicates the session name t field indicates the duration while a session is valid. If this object is set to 'true'(enabled), SDP will NOT include the fields s, t, and o. If this object is set to 'false', then it indicates that the o, s, t lines be built before sending SDP (Session Description Protocol). ")


class _CXgcpMediaGwAckSdpEnabled_Type(TruthValue):
    """Custom type cXgcpMediaGwAckSdpEnabled based on TruthValue"""
    defaultValue = 2


_CXgcpMediaGwAckSdpEnabled_Type.__name__ = "TruthValue"
_CXgcpMediaGwAckSdpEnabled_Object = MibTableColumn
cXgcpMediaGwAckSdpEnabled = _CXgcpMediaGwAckSdpEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 10),
    _CXgcpMediaGwAckSdpEnabled_Type()
)
cXgcpMediaGwAckSdpEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwAckSdpEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwAckSdpEnabled.setDescription("This object specifies the ACK SDP is enabled or not. If this object is set to 'true', then it sends ADP with ACK when CODEC or reportable NTE delta changed, or an attempt is made to change CODEC, VAD, Packet-period, echo cancellation during FAX/modem mode. ")


class _CXgcpMediaGwUndottedNotation_Type(TruthValue):
    """Custom type cXgcpMediaGwUndottedNotation based on TruthValue"""
    defaultValue = 2


_CXgcpMediaGwUndottedNotation_Type.__name__ = "TruthValue"
_CXgcpMediaGwUndottedNotation_Object = MibTableColumn
cXgcpMediaGwUndottedNotation = _CXgcpMediaGwUndottedNotation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 11),
    _CXgcpMediaGwUndottedNotation_Type()
)
cXgcpMediaGwUndottedNotation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwUndottedNotation.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwUndottedNotation.setDescription("This object enables/disables the undotted notation for CODEC. This object is used to set CODEC notation to 'dotted' or 'undotted' in SDP between the gateway and the call agent. For example, 'G.726' is 'dotted', while 'G726' is 'undotted'. If it is set to 'true', then the 'undotted' notation for CODEC is enabled. ")


class _CXgcpMediaGwQuarantineProcess_Type(TruthValue):
    """Custom type cXgcpMediaGwQuarantineProcess based on TruthValue"""
    defaultValue = 2


_CXgcpMediaGwQuarantineProcess_Type.__name__ = "TruthValue"
_CXgcpMediaGwQuarantineProcess_Object = MibTableColumn
cXgcpMediaGwQuarantineProcess = _CXgcpMediaGwQuarantineProcess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 12),
    _CXgcpMediaGwQuarantineProcess_Type()
)
cXgcpMediaGwQuarantineProcess.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwQuarantineProcess.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwQuarantineProcess.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : Section 3.2.2.12. QuarantineHandling")
if mibBuilder.loadTexts:
    cXgcpMediaGwQuarantineProcess.setDescription("This object is used to determine how to handle persistent events. If this object is set to 'true', the quarantined events should be processed, otherwise the quarantined events is discarded. ")


class _CXgcpMediaGwQuarantineLoop_Type(TruthValue):
    """Custom type cXgcpMediaGwQuarantineLoop based on TruthValue"""
    defaultValue = 1


_CXgcpMediaGwQuarantineLoop_Type.__name__ = "TruthValue"
_CXgcpMediaGwQuarantineLoop_Object = MibTableColumn
cXgcpMediaGwQuarantineLoop = _CXgcpMediaGwQuarantineLoop_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 13),
    _CXgcpMediaGwQuarantineLoop_Type()
)
cXgcpMediaGwQuarantineLoop.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwQuarantineLoop.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwQuarantineLoop.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : Section 2.3.2. NotificationRequest ")
if mibBuilder.loadTexts:
    cXgcpMediaGwQuarantineLoop.setDescription("This object controls the default quarantine mode. If this object is set to 'true', the default quarantine mode is 'loop', not 'step'. When this object is set to 'true', the gateway is expected to generate multiple notifications (loop), not at most one notification (step by step), in response to quarantined events. This object will be ignored if the object cXgcpMediaGwQuarantineProcess is set to 'false'. ")


class _CXgcpMediaGwQuarantinePersist_Type(TruthValue):
    """Custom type cXgcpMediaGwQuarantinePersist based on TruthValue"""
    defaultValue = 2


_CXgcpMediaGwQuarantinePersist_Type.__name__ = "TruthValue"
_CXgcpMediaGwQuarantinePersist_Object = MibTableColumn
cXgcpMediaGwQuarantinePersist = _CXgcpMediaGwQuarantinePersist_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 14),
    _CXgcpMediaGwQuarantinePersist_Type()
)
cXgcpMediaGwQuarantinePersist.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwQuarantinePersist.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwQuarantinePersist.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : Section 2.3.2. NotificationRequest")
if mibBuilder.loadTexts:
    cXgcpMediaGwQuarantinePersist.setDescription("This object specifies how the persist events will be handled in quarantine processing. If this object is set to 'true', the persistent events bypass quarantine buffer. This object will be ignored if the object cXgcpMediaGwQuarantineProcess is set to 'false'. ")


class _CXgcpMediaGwPiggybackMsg_Type(TruthValue):
    """Custom type cXgcpMediaGwPiggybackMsg based on TruthValue"""
    defaultValue = 1


_CXgcpMediaGwPiggybackMsg_Type.__name__ = "TruthValue"
_CXgcpMediaGwPiggybackMsg_Object = MibTableColumn
cXgcpMediaGwPiggybackMsg = _CXgcpMediaGwPiggybackMsg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 15),
    _CXgcpMediaGwPiggybackMsg_Type()
)
cXgcpMediaGwPiggybackMsg.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwPiggybackMsg.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwPiggybackMsg.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : Section 3.6.4. Piggy backing")
if mibBuilder.loadTexts:
    cXgcpMediaGwPiggybackMsg.setDescription("This object enables/disables the piggyback message generating. If the piggyback message generating is enabled, a call agent can send several MGCP messages in the same UDP packets to the gateway. ")


class _CXgcpMediaGwMaxMsgSize_Type(Integer32):
    """Custom type cXgcpMediaGwMaxMsgSize based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CXgcpMediaGwMaxMsgSize_Type.__name__ = "Integer32"
_CXgcpMediaGwMaxMsgSize_Object = MibTableColumn
cXgcpMediaGwMaxMsgSize = _CXgcpMediaGwMaxMsgSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 16),
    _CXgcpMediaGwMaxMsgSize_Type()
)
cXgcpMediaGwMaxMsgSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwMaxMsgSize.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwMaxMsgSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cXgcpMediaGwMaxMsgSize.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : Section 2.3.8 Audit Endpoint ")
if mibBuilder.loadTexts:
    cXgcpMediaGwMaxMsgSize.setDescription("This object specifies the maximum allowed xGCP message size which is used for checking if the size will be supported by the call agent via (AuditEndPoint) response. A value of 0 means that there is no limit to the size of the XGCP message.")
_CXgcpMediaGwLastFailMgcAddrType_Type = InetAddressType
_CXgcpMediaGwLastFailMgcAddrType_Object = MibTableColumn
cXgcpMediaGwLastFailMgcAddrType = _CXgcpMediaGwLastFailMgcAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 17),
    _CXgcpMediaGwLastFailMgcAddrType_Type()
)
cXgcpMediaGwLastFailMgcAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpMediaGwLastFailMgcAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwLastFailMgcAddrType.setDescription("This object indicates the address type, either IPv4 or IPv6, of cxeCallCtrlLastFailMgcAddr.")
_CXgcpMediaGwLastFailMgcAddr_Type = InetAddress
_CXgcpMediaGwLastFailMgcAddr_Object = MibTableColumn
cXgcpMediaGwLastFailMgcAddr = _CXgcpMediaGwLastFailMgcAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 18),
    _CXgcpMediaGwLastFailMgcAddr_Type()
)
cXgcpMediaGwLastFailMgcAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpMediaGwLastFailMgcAddr.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwLastFailMgcAddr.setDescription("This object indicates the address of last MGC which the media gateway had tried to communicate with but failed.")
_CXgcpMediaGwDtmfRelay_Type = TruthValue
_CXgcpMediaGwDtmfRelay_Object = MibTableColumn
cXgcpMediaGwDtmfRelay = _CXgcpMediaGwDtmfRelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 19),
    _CXgcpMediaGwDtmfRelay_Type()
)
cXgcpMediaGwDtmfRelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwDtmfRelay.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwDtmfRelay.setDescription("When this object is set to 'true', the digits will be sent as peer-to-peer packet in the bearer. When this object is set to 'false', the digits will be sent as regular voice packets in the bearer. For low complexity CODECS (such as G.711), the preferred value for this object could be 'false'. For high complexity CODECS (such as G.729A), the preferred value for this object should be 'true', otherwise the digits may not get recognized properly at the remote end.")


class _CXgcpMediaGwCaleaEnabled_Type(TruthValue):
    """Custom type cXgcpMediaGwCaleaEnabled based on TruthValue"""
    defaultValue = 2


_CXgcpMediaGwCaleaEnabled_Type.__name__ = "TruthValue"
_CXgcpMediaGwCaleaEnabled_Object = MibTableColumn
cXgcpMediaGwCaleaEnabled = _CXgcpMediaGwCaleaEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 20),
    _CXgcpMediaGwCaleaEnabled_Type()
)
cXgcpMediaGwCaleaEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwCaleaEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwCaleaEnabled.setDescription("CALEA, Communication Assistance for Law Enforcement Act, is a feature that allows for a lawful intercept of a call details and call contents originating or terminating on specific terminals. CALEA feature can be turned on or off. A value 'true' specifies CALEA enabled and a value 'false' specifies CALEA disabled.")


class _CXgcpMediaGwConfiguredPackages_Type(Bits):
    """Custom type cXgcpMediaGwConfiguredPackages based on Bits"""
    namedValues = NamedValues(
        *(("notFound", 0),
          ("packageDC", 1),
          ("packageG", 2),
          ("packageD", 3),
          ("packageM", 4),
          ("packageT", 5),
          ("packageL", 6),
          ("packageH", 7),
          ("packageR", 8),
          ("packageN", 9),
          ("packageA", 10),
          ("packageS", 11),
          ("packageATM", 12),
          ("packageMS", 13),
          ("packageDT", 14),
          ("packageMO", 15),
          ("packageRES", 16),
          ("packageSASDI", 17),
          ("packageIT", 18),
          ("packageMT", 19),
          ("packageB", 20),
          ("packageSST", 21),
          ("packageMDR", 22),
          ("packageFXR", 23),
          ("packageBA", 24),
          ("packageMD", 25),
          ("packageNAS", 26),
          ("packageMDSTE", 27),
          ("packagePRE", 28),
          ("packageLCS", 29),
          ("packageSRTP", 30),
          ("packageFM", 31))
    )

_CXgcpMediaGwConfiguredPackages_Type.__name__ = "Bits"
_CXgcpMediaGwConfiguredPackages_Object = MibTableColumn
cXgcpMediaGwConfiguredPackages = _CXgcpMediaGwConfiguredPackages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 21),
    _CXgcpMediaGwConfiguredPackages_Type()
)
cXgcpMediaGwConfiguredPackages.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwConfiguredPackages.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwConfiguredPackages.setReference("RFC2705 - Media Gateway Control Protocol (MGCP) version 1.0 : 6.1. Basic packages ")
if mibBuilder.loadTexts:
    cXgcpMediaGwConfiguredPackages.setDescription("This object represents the bit map of MGCP packages configured and supported in the gateway. Bit 0 - Not Found Bit 1 - Package DC (Don't care package) Bit 2 - Package G (Generic package) Bit 3 - Package D (DTMF package) Bit 4 - Package M (MF package) Bit 5 - Package T (Trunk package) Bit 6 - Package L (Line package) Bit 7 - Package H (Handset package) Bit 8 - Package R (RTP package) Bit 9 - Package N (NAS package) Bit 10 - Package A (Announcement Server package) Bit 11 - Package S (Script package) Bit 12 - Package ATM (ATM package) Bit 13 - Package MS (MF CAS package) Bit 14 - Package DT (DTMF CAS package) Bit 15 - Package MO (MO package) Bit 16 - Package RES (RES package) Bit 17 - Package S_ASDI (ASDI package (S) NCS) Bit 18 - Package IT (IT package (S) TGCP) Bit 19 - Package MT (MT package) Bit 20 - Package B (B package) Bit 21 - Package SST (SST package) Bit 22 - Package MDR (MDR package) Bit 23 - Package FXR (FAX package) Bit 24 - Package BA (Bulk Audit package) Bit 25 - Package MD (MD package) Bit 26 - Package NAS (Network Access Server package) Bit 27 - Package MDSTE (Modem relay Secure Telephone Equipment package) Bit 28 - Package PRE (PRE package) Bit 29 - Package LCS (MGCP Line Control Signaling package) Bit 33 - Package SRTP (Secure RTP package) Bit 31 - Package FM (Media Format Package) The value 0 means there is no supported packages. ")


class _CXgcpMediaGwConnOosRsipBehavior_Type(Integer32):
    """Custom type cXgcpMediaGwConnOosRsipBehavior based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sendDlcx", 1),
          ("rsipOnly", 2))
    )


_CXgcpMediaGwConnOosRsipBehavior_Type.__name__ = "Integer32"
_CXgcpMediaGwConnOosRsipBehavior_Object = MibTableColumn
cXgcpMediaGwConnOosRsipBehavior = _CXgcpMediaGwConnOosRsipBehavior_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 22),
    _CXgcpMediaGwConnOosRsipBehavior_Type()
)
cXgcpMediaGwConnOosRsipBehavior.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwConnOosRsipBehavior.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwConnOosRsipBehavior.setDescription("This object specifies the RSIP behavior of the endpoints with active calls (in connections) when they are forced to out-of-service. The following values can be set for this object: sendDlcx - The media gateway sends RSIP-graceful and then individual DLCX command to delete the endpoints of each connection and its children before it sends out RSIP-forced command when an endpoint goes into alarm or placed out-of-service forcefully through the user command if the endpoint or its children has any calls (in connections). rsipOnly - The media gateway sends out RSIP-forced command, and delete the connections without any DLCX or RSIP-graceful command. This object is applicable only if the endpoint or its children have any calls. If there are no calls on the endpoint, the media gateway sends RSIP-forced command when the endpoint is forced to out-of-service.")


class _CXgcpMediaGwLongDurTimer_Type(Integer32):
    """Custom type cXgcpMediaGwLongDurTimer based on Integer32"""
    defaultValue = 3600

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65536),
    )


_CXgcpMediaGwLongDurTimer_Type.__name__ = "Integer32"
_CXgcpMediaGwLongDurTimer_Object = MibTableColumn
cXgcpMediaGwLongDurTimer = _CXgcpMediaGwLongDurTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 23),
    _CXgcpMediaGwLongDurTimer_Type()
)
cXgcpMediaGwLongDurTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwLongDurTimer.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwLongDurTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cXgcpMediaGwLongDurTimer.setDescription("This object specifies the long duration timer. It is used to define the long duration of a connection. Once the timer expires, a notification will be sent to the MGC to indicate that a connection has established for the defined long duration.")


class _CXgcpMediaGwProfile_Type(CCallControlProfileIndexOrZero):
    """Custom type cXgcpMediaGwProfile based on CCallControlProfileIndexOrZero"""
    defaultValue = 0


_CXgcpMediaGwProfile_Type.__name__ = "CCallControlProfileIndexOrZero"
_CXgcpMediaGwProfile_Object = MibTableColumn
cXgcpMediaGwProfile = _CXgcpMediaGwProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 24),
    _CXgcpMediaGwProfile_Type()
)
cXgcpMediaGwProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwProfile.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwProfile.setDescription("This object specifies the XGCP profile in the media gateway level. The value of 0 means the XGCP default profile is used in the media gateway level. If the value of ccasIfExtVoiceCfgCcntrlProfile is 0, then the endpoint uses the profile specified in this object.")


class _CXgcpMediaGwAnnexabSdpEnabled_Type(TruthValue):
    """Custom type cXgcpMediaGwAnnexabSdpEnabled based on TruthValue"""
    defaultValue = 2


_CXgcpMediaGwAnnexabSdpEnabled_Type.__name__ = "TruthValue"
_CXgcpMediaGwAnnexabSdpEnabled_Object = MibTableColumn
cXgcpMediaGwAnnexabSdpEnabled = _CXgcpMediaGwAnnexabSdpEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 2, 1, 1, 25),
    _CXgcpMediaGwAnnexabSdpEnabled_Type()
)
cXgcpMediaGwAnnexabSdpEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXgcpMediaGwAnnexabSdpEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwAnnexabSdpEnabled.setDescription("This object specifies the format for parsing or generating G.723 or G.729 codec in SDP message for the media gateway. The value 'true' means using Annex A and B in fmtp line complying with RFC 3555. The value 'false' means using Annex A and B in SDP attribute codec string.")
_CXgcpStats_ObjectIdentity = ObjectIdentity
cXgcpStats = _CXgcpStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3)
)
_CXgcpMsgStatsTable_Object = MibTable
cXgcpMsgStatsTable = _CXgcpMsgStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cXgcpMsgStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMsgStatsTable.setDescription("This table contains statistical information on the transmitted and received network messages between MG and MGC, since the MG reset. The entries in this table are uniquly identified by the VMG index and the MGC address. This table contains statistics of the most recently received 64 MGC addressess for every VMG present in the device. When a new address is received and the number of entries for this MGC exceeds 64, then a least recently received entry is deleted.")
_CXgcpMsgStatsEntry_Object = MibTableRow
cXgcpMsgStatsEntry = _CXgcpMsgStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 1, 1)
)
cXgcpMsgStatsEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-XGCP-MIB", "cXgcpMsgStatsIndex"),
)
if mibBuilder.loadTexts:
    cXgcpMsgStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMsgStatsEntry.setDescription("This entry contains the statistical information on the received and transmitted network messages with the associated MGC address.")


class _CXgcpMsgStatsIndex_Type(Integer32):
    """Custom type cXgcpMsgStatsIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_CXgcpMsgStatsIndex_Type.__name__ = "Integer32"
_CXgcpMsgStatsIndex_Object = MibTableColumn
cXgcpMsgStatsIndex = _CXgcpMsgStatsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 1, 1, 1),
    _CXgcpMsgStatsIndex_Type()
)
cXgcpMsgStatsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cXgcpMsgStatsIndex.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMsgStatsIndex.setDescription("A unique index to identify a specific MGC address for tracking xGCP statistics between MGC and MG.")
_CXgcpMsgStatsMgcIPAddressType_Type = InetAddressType
_CXgcpMsgStatsMgcIPAddressType_Object = MibTableColumn
cXgcpMsgStatsMgcIPAddressType = _CXgcpMsgStatsMgcIPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 1, 1, 2),
    _CXgcpMsgStatsMgcIPAddressType_Type()
)
cXgcpMsgStatsMgcIPAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpMsgStatsMgcIPAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMsgStatsMgcIPAddressType.setDescription("This object indicates the address type of cXgcpMsgStatsMgcIPAddress. ")
_CXgcpMsgStatsMgcIPAddress_Type = InetAddress
_CXgcpMsgStatsMgcIPAddress_Object = MibTableColumn
cXgcpMsgStatsMgcIPAddress = _CXgcpMsgStatsMgcIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 1, 1, 3),
    _CXgcpMsgStatsMgcIPAddress_Type()
)
cXgcpMsgStatsMgcIPAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpMsgStatsMgcIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMsgStatsMgcIPAddress.setDescription("This object indicates IP address of the MGC. The IP address should be unique on the table.")
_CXgcpMsgStatsSuccessMessages_Type = Counter32
_CXgcpMsgStatsSuccessMessages_Object = MibTableColumn
cXgcpMsgStatsSuccessMessages = _CXgcpMsgStatsSuccessMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 1, 1, 4),
    _CXgcpMsgStatsSuccessMessages_Type()
)
cXgcpMsgStatsSuccessMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpMsgStatsSuccessMessages.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMsgStatsSuccessMessages.setDescription("This object indicates the number of successful messages that communicate with the MGC on that IP address. Successful messages apply to both transmit and receive messages. Transmit: Positive ACK received from the MGC. Receive : Positive ACK sent to the MGC. This implies that the format of the message is correct and the request can be fulfilled.")
_CXgcpMsgStatsFailMessages_Type = Counter32
_CXgcpMsgStatsFailMessages_Object = MibTableColumn
cXgcpMsgStatsFailMessages = _CXgcpMsgStatsFailMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 1, 1, 5),
    _CXgcpMsgStatsFailMessages_Type()
)
cXgcpMsgStatsFailMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpMsgStatsFailMessages.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMsgStatsFailMessages.setDescription("This object indicates the number of failed messages that communicate with the MGC on that IP address. Failed messages apply to both transmit and receive messages. Transmit: Either NAK has been received from the MGC or message times out waiting for ACK. Receive: Format of the received message is bad or the request was NAK'ed.")
_CXgcpMsgStatsIncompleteMessages_Type = Counter32
_CXgcpMsgStatsIncompleteMessages_Object = MibTableColumn
cXgcpMsgStatsIncompleteMessages = _CXgcpMsgStatsIncompleteMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 1, 1, 6),
    _CXgcpMsgStatsIncompleteMessages_Type()
)
cXgcpMsgStatsIncompleteMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpMsgStatsIncompleteMessages.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMsgStatsIncompleteMessages.setDescription("This object indicates the number of transmit messages for which time out occurred while waiting for an ACK.")
_CXgcpStatsTable_Object = MibTable
cXgcpStatsTable = _CXgcpStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cXgcpStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsTable.setDescription("This table contains information on the received and transmitted network messages, based on each message type, for all the VMGs present in the device. The table will have one entry for every VMG present in the device. When a new MG is instantiated, the device creates an entry. The entry is destroyed if the associated VMG is terminated.")
_CXgcpStatsEntry_Object = MibTableRow
cXgcpStatsEntry = _CXgcpStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1)
)
cXgcpStatsEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
)
if mibBuilder.loadTexts:
    cXgcpStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsEntry.setDescription("This entry contains the information on the associated VMG's received and transmitted network messages. The value of each statistical object is incremented when the MG receives or transmits an XGCP message corresponding to that object type. All these values are set to '0' upon restarting of the VMG.")
_CXgcpStatsUdpRxPkts_Type = Counter32
_CXgcpStatsUdpRxPkts_Object = MibTableColumn
cXgcpStatsUdpRxPkts = _CXgcpStatsUdpRxPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 1),
    _CXgcpStatsUdpRxPkts_Type()
)
cXgcpStatsUdpRxPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsUdpRxPkts.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsUdpRxPkts.setDescription("Number of UDP packets received from all the MGCs.")
_CXgcpStatsUdpTxPkts_Type = Counter32
_CXgcpStatsUdpTxPkts_Object = MibTableColumn
cXgcpStatsUdpTxPkts = _CXgcpStatsUdpTxPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 2),
    _CXgcpStatsUdpTxPkts_Type()
)
cXgcpStatsUdpTxPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsUdpTxPkts.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsUdpTxPkts.setDescription("Number of UDP packets sent to all the MGCs.")
_CXgcpStatsUnRecRxPkts_Type = Counter32
_CXgcpStatsUnRecRxPkts_Object = MibTableColumn
cXgcpStatsUnRecRxPkts = _CXgcpStatsUnRecRxPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 3),
    _CXgcpStatsUnRecRxPkts_Type()
)
cXgcpStatsUnRecRxPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsUnRecRxPkts.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsUnRecRxPkts.setDescription("Number of unrecognized UDP packets received from all the MGCs.")
_CXgcpStatsMsgParsingErrors_Type = Counter32
_CXgcpStatsMsgParsingErrors_Object = MibTableColumn
cXgcpStatsMsgParsingErrors = _CXgcpStatsMsgParsingErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 4),
    _CXgcpStatsMsgParsingErrors_Type()
)
cXgcpStatsMsgParsingErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsMsgParsingErrors.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsMsgParsingErrors.setDescription("Number of messages with parsing errors received from all the MGCs.")
_CXgcpStatsDupAckTxMsgs_Type = Counter32
_CXgcpStatsDupAckTxMsgs_Object = MibTableColumn
cXgcpStatsDupAckTxMsgs = _CXgcpStatsDupAckTxMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 5),
    _CXgcpStatsDupAckTxMsgs_Type()
)
cXgcpStatsDupAckTxMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsDupAckTxMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsDupAckTxMsgs.setDescription("Number of duplicate response messages sent to the MGCs.")
_CXgcpStatsInvalidVerCount_Type = Counter32
_CXgcpStatsInvalidVerCount_Object = MibTableColumn
cXgcpStatsInvalidVerCount = _CXgcpStatsInvalidVerCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 6),
    _CXgcpStatsInvalidVerCount_Type()
)
cXgcpStatsInvalidVerCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsInvalidVerCount.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsInvalidVerCount.setDescription("Number of invalid protocol version messages received from all the MGCs.")
_CXgcpStatsUnknownMgcRxPkts_Type = Counter32
_CXgcpStatsUnknownMgcRxPkts_Object = MibTableColumn
cXgcpStatsUnknownMgcRxPkts = _CXgcpStatsUnknownMgcRxPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 7),
    _CXgcpStatsUnknownMgcRxPkts_Type()
)
cXgcpStatsUnknownMgcRxPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsUnknownMgcRxPkts.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsUnknownMgcRxPkts.setDescription("Number of unknown message packets received from all the MGCs.")
_CXgcpStatsAckTxMsgs_Type = Counter32
_CXgcpStatsAckTxMsgs_Object = MibTableColumn
cXgcpStatsAckTxMsgs = _CXgcpStatsAckTxMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 8),
    _CXgcpStatsAckTxMsgs_Type()
)
cXgcpStatsAckTxMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsAckTxMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsAckTxMsgs.setDescription("Number of acknowledgment messages sent by the MG.")
_CXgcpStatsNackTxMsgs_Type = Counter32
_CXgcpStatsNackTxMsgs_Object = MibTableColumn
cXgcpStatsNackTxMsgs = _CXgcpStatsNackTxMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 9),
    _CXgcpStatsNackTxMsgs_Type()
)
cXgcpStatsNackTxMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsNackTxMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsNackTxMsgs.setDescription("Number of negative acknowledgment messages sent by the MG.")
_CXgcpStatsAckRxMsgs_Type = Counter32
_CXgcpStatsAckRxMsgs_Object = MibTableColumn
cXgcpStatsAckRxMsgs = _CXgcpStatsAckRxMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 10),
    _CXgcpStatsAckRxMsgs_Type()
)
cXgcpStatsAckRxMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsAckRxMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsAckRxMsgs.setDescription("Number of acknowledgment messages received by the MG.")
_CXgcpStatsNackRxMsgs_Type = Counter32
_CXgcpStatsNackRxMsgs_Object = MibTableColumn
cXgcpStatsNackRxMsgs = _CXgcpStatsNackRxMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 11),
    _CXgcpStatsNackRxMsgs_Type()
)
cXgcpStatsNackRxMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsNackRxMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsNackRxMsgs.setDescription("Number of negative acknowledgment messages received by the MG.")
_CXgcpStatsRxCrcxs_Type = Counter32
_CXgcpStatsRxCrcxs_Object = MibTableColumn
cXgcpStatsRxCrcxs = _CXgcpStatsRxCrcxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 12),
    _CXgcpStatsRxCrcxs_Type()
)
cXgcpStatsRxCrcxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxCrcxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxCrcxs.setDescription("Number of CRCX messages received by the MG.")
_CXgcpStatsRxSuccCrcxs_Type = Counter32
_CXgcpStatsRxSuccCrcxs_Object = MibTableColumn
cXgcpStatsRxSuccCrcxs = _CXgcpStatsRxSuccCrcxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 13),
    _CXgcpStatsRxSuccCrcxs_Type()
)
cXgcpStatsRxSuccCrcxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxSuccCrcxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxSuccCrcxs.setDescription("Number of CRCX messages received, that were successful.")
_CXgcpStatsRxFailCrcxs_Type = Counter32
_CXgcpStatsRxFailCrcxs_Object = MibTableColumn
cXgcpStatsRxFailCrcxs = _CXgcpStatsRxFailCrcxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 14),
    _CXgcpStatsRxFailCrcxs_Type()
)
cXgcpStatsRxFailCrcxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxFailCrcxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxFailCrcxs.setDescription("Number of CRCX messages received, that failed.")
_CXgcpStatsRxDlcxs_Type = Counter32
_CXgcpStatsRxDlcxs_Object = MibTableColumn
cXgcpStatsRxDlcxs = _CXgcpStatsRxDlcxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 15),
    _CXgcpStatsRxDlcxs_Type()
)
cXgcpStatsRxDlcxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxDlcxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxDlcxs.setDescription("Number of DLCX messages received.")
_CXgcpStatsRxSuccDlcxs_Type = Counter32
_CXgcpStatsRxSuccDlcxs_Object = MibTableColumn
cXgcpStatsRxSuccDlcxs = _CXgcpStatsRxSuccDlcxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 16),
    _CXgcpStatsRxSuccDlcxs_Type()
)
cXgcpStatsRxSuccDlcxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxSuccDlcxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxSuccDlcxs.setDescription("Number of DLCX messages received, that were successful.")
_CXgcpStatsRxFailDlcxs_Type = Counter32
_CXgcpStatsRxFailDlcxs_Object = MibTableColumn
cXgcpStatsRxFailDlcxs = _CXgcpStatsRxFailDlcxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 17),
    _CXgcpStatsRxFailDlcxs_Type()
)
cXgcpStatsRxFailDlcxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxFailDlcxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxFailDlcxs.setDescription("Number of DLCX messages received, that failed.")
_CXgcpStatsTxDlcxs_Type = Counter32
_CXgcpStatsTxDlcxs_Object = MibTableColumn
cXgcpStatsTxDlcxs = _CXgcpStatsTxDlcxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 18),
    _CXgcpStatsTxDlcxs_Type()
)
cXgcpStatsTxDlcxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsTxDlcxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsTxDlcxs.setDescription("Number of DLCX messages sent.")
_CXgcpStatsTxSuccDlcxs_Type = Counter32
_CXgcpStatsTxSuccDlcxs_Object = MibTableColumn
cXgcpStatsTxSuccDlcxs = _CXgcpStatsTxSuccDlcxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 19),
    _CXgcpStatsTxSuccDlcxs_Type()
)
cXgcpStatsTxSuccDlcxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsTxSuccDlcxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsTxSuccDlcxs.setDescription("Number of DLCX messages sent, that were successful.")
_CXgcpStatsTxFailDlcxs_Type = Counter32
_CXgcpStatsTxFailDlcxs_Object = MibTableColumn
cXgcpStatsTxFailDlcxs = _CXgcpStatsTxFailDlcxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 20),
    _CXgcpStatsTxFailDlcxs_Type()
)
cXgcpStatsTxFailDlcxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsTxFailDlcxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsTxFailDlcxs.setDescription("Number of DLCX messages sent, that failed.")
_CXgcpStatsRxMdcxs_Type = Counter32
_CXgcpStatsRxMdcxs_Object = MibTableColumn
cXgcpStatsRxMdcxs = _CXgcpStatsRxMdcxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 21),
    _CXgcpStatsRxMdcxs_Type()
)
cXgcpStatsRxMdcxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxMdcxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxMdcxs.setDescription("Number of MDCX messages received.")
_CXgcpStatsRxSuccMdcxs_Type = Counter32
_CXgcpStatsRxSuccMdcxs_Object = MibTableColumn
cXgcpStatsRxSuccMdcxs = _CXgcpStatsRxSuccMdcxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 22),
    _CXgcpStatsRxSuccMdcxs_Type()
)
cXgcpStatsRxSuccMdcxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxSuccMdcxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxSuccMdcxs.setDescription("Number of MDCX messages received, that were successful.")
_CXgcpStatsRxFailMdcxs_Type = Counter32
_CXgcpStatsRxFailMdcxs_Object = MibTableColumn
cXgcpStatsRxFailMdcxs = _CXgcpStatsRxFailMdcxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 23),
    _CXgcpStatsRxFailMdcxs_Type()
)
cXgcpStatsRxFailMdcxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxFailMdcxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxFailMdcxs.setDescription("Number of MDCX messages received, that failed.")
_CXgcpStatsRxRqnts_Type = Counter32
_CXgcpStatsRxRqnts_Object = MibTableColumn
cXgcpStatsRxRqnts = _CXgcpStatsRxRqnts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 24),
    _CXgcpStatsRxRqnts_Type()
)
cXgcpStatsRxRqnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxRqnts.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxRqnts.setDescription("Number of RQNT messages received.")
_CXgcpStatsRxSuccRqnts_Type = Counter32
_CXgcpStatsRxSuccRqnts_Object = MibTableColumn
cXgcpStatsRxSuccRqnts = _CXgcpStatsRxSuccRqnts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 25),
    _CXgcpStatsRxSuccRqnts_Type()
)
cXgcpStatsRxSuccRqnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxSuccRqnts.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxSuccRqnts.setDescription("Number of RQNT messages received, that were successful.")
_CXgcpStatsRxFailRqnts_Type = Counter32
_CXgcpStatsRxFailRqnts_Object = MibTableColumn
cXgcpStatsRxFailRqnts = _CXgcpStatsRxFailRqnts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 26),
    _CXgcpStatsRxFailRqnts_Type()
)
cXgcpStatsRxFailRqnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxFailRqnts.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxFailRqnts.setDescription("Number of RQNT messages received, that failed.")
_CXgcpStatsRxAucxs_Type = Counter32
_CXgcpStatsRxAucxs_Object = MibTableColumn
cXgcpStatsRxAucxs = _CXgcpStatsRxAucxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 27),
    _CXgcpStatsRxAucxs_Type()
)
cXgcpStatsRxAucxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxAucxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxAucxs.setDescription("Number of AUCX messages received.")
_CXgcpStatsRxSuccAucxs_Type = Counter32
_CXgcpStatsRxSuccAucxs_Object = MibTableColumn
cXgcpStatsRxSuccAucxs = _CXgcpStatsRxSuccAucxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 28),
    _CXgcpStatsRxSuccAucxs_Type()
)
cXgcpStatsRxSuccAucxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxSuccAucxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxSuccAucxs.setDescription("Number of AUCX messages received, that were successful.")
_CXgcpStatsRxFailAucxs_Type = Counter32
_CXgcpStatsRxFailAucxs_Object = MibTableColumn
cXgcpStatsRxFailAucxs = _CXgcpStatsRxFailAucxs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 29),
    _CXgcpStatsRxFailAucxs_Type()
)
cXgcpStatsRxFailAucxs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxFailAucxs.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxFailAucxs.setDescription("Number of AUCX messages received, that failed.")
_CXgcpStatsRxAueps_Type = Counter32
_CXgcpStatsRxAueps_Object = MibTableColumn
cXgcpStatsRxAueps = _CXgcpStatsRxAueps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 30),
    _CXgcpStatsRxAueps_Type()
)
cXgcpStatsRxAueps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxAueps.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxAueps.setDescription("Number of AUEP messages received.")
_CXgcpStatsRxSuccAueps_Type = Counter32
_CXgcpStatsRxSuccAueps_Object = MibTableColumn
cXgcpStatsRxSuccAueps = _CXgcpStatsRxSuccAueps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 31),
    _CXgcpStatsRxSuccAueps_Type()
)
cXgcpStatsRxSuccAueps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxSuccAueps.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxSuccAueps.setDescription("Number of AUEP messages received, that were successful.")
_CXgcpStatsRxFailAueps_Type = Counter32
_CXgcpStatsRxFailAueps_Object = MibTableColumn
cXgcpStatsRxFailAueps = _CXgcpStatsRxFailAueps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 32),
    _CXgcpStatsRxFailAueps_Type()
)
cXgcpStatsRxFailAueps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsRxFailAueps.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsRxFailAueps.setDescription("Number of AUEP messages received, that failed.")
_CXgcpStatsTxRsips_Type = Counter32
_CXgcpStatsTxRsips_Object = MibTableColumn
cXgcpStatsTxRsips = _CXgcpStatsTxRsips_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 33),
    _CXgcpStatsTxRsips_Type()
)
cXgcpStatsTxRsips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsTxRsips.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsTxRsips.setDescription("Number of RSIP messages sent.")
_CXgcpStatsTxSuccRsips_Type = Counter32
_CXgcpStatsTxSuccRsips_Object = MibTableColumn
cXgcpStatsTxSuccRsips = _CXgcpStatsTxSuccRsips_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 34),
    _CXgcpStatsTxSuccRsips_Type()
)
cXgcpStatsTxSuccRsips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsTxSuccRsips.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsTxSuccRsips.setDescription("Number of RSIP messages sent, that were successful.")
_CXgcpStatsTxFailRsips_Type = Counter32
_CXgcpStatsTxFailRsips_Object = MibTableColumn
cXgcpStatsTxFailRsips = _CXgcpStatsTxFailRsips_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 35),
    _CXgcpStatsTxFailRsips_Type()
)
cXgcpStatsTxFailRsips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsTxFailRsips.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsTxFailRsips.setDescription("Number of RSIP messages sent, that failed.")
_CXgcpStatsTxNotifies_Type = Counter32
_CXgcpStatsTxNotifies_Object = MibTableColumn
cXgcpStatsTxNotifies = _CXgcpStatsTxNotifies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 36),
    _CXgcpStatsTxNotifies_Type()
)
cXgcpStatsTxNotifies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsTxNotifies.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsTxNotifies.setDescription("Number of NTFY messages sent.")
_CXgcpStatsTxSuccNotifies_Type = Counter32
_CXgcpStatsTxSuccNotifies_Object = MibTableColumn
cXgcpStatsTxSuccNotifies = _CXgcpStatsTxSuccNotifies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 37),
    _CXgcpStatsTxSuccNotifies_Type()
)
cXgcpStatsTxSuccNotifies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsTxSuccNotifies.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsTxSuccNotifies.setDescription("Number of NTFY messages sent, that were successful.")
_CXgcpStatsTxFailNotifies_Type = Counter32
_CXgcpStatsTxFailNotifies_Object = MibTableColumn
cXgcpStatsTxFailNotifies = _CXgcpStatsTxFailNotifies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 3, 2, 1, 38),
    _CXgcpStatsTxFailNotifies_Type()
)
cXgcpStatsTxFailNotifies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpStatsTxFailNotifies.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsTxFailNotifies.setDescription("Number of NTFY messages sent, that failed.")
_CXgcpConnection_ObjectIdentity = ObjectIdentity
cXgcpConnection = _CXgcpConnection_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4)
)
_CXgcpConnectionTable_Object = MibTable
cXgcpConnectionTable = _CXgcpConnectionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cXgcpConnectionTable.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnectionTable.setDescription("This table contains information on the active connections of all the VMGs present in the device. A MG may have zero or more number of calls at any given time. Each call consists of one or more connection. The table will have one entry per VMG per connection present in the device. When a new connection is established, the device creates an entry. The entry is destroyed if the associated connection is torn down.")
_CXgcpConnectionEntry_Object = MibTableRow
cXgcpConnectionEntry = _CXgcpConnectionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1)
)
cXgcpConnectionEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-XGCP-MIB", "cXgcpConnId"),
)
if mibBuilder.loadTexts:
    cXgcpConnectionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnectionEntry.setDescription("This entry contains the information about an active connection.")


class _CXgcpConnId_Type(Unsigned32):
    """Custom type cXgcpConnId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CXgcpConnId_Type.__name__ = "Unsigned32"
_CXgcpConnId_Object = MibTableColumn
cXgcpConnId = _CXgcpConnId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 1),
    _CXgcpConnId_Type()
)
cXgcpConnId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cXgcpConnId.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnId.setDescription("Connection ID generated by the gateway and sent in the ACK message.")
_CXgcpConnEndPoint_Type = SnmpAdminString
_CXgcpConnEndPoint_Object = MibTableColumn
cXgcpConnEndPoint = _CXgcpConnEndPoint_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 2),
    _CXgcpConnEndPoint_Type()
)
cXgcpConnEndPoint.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnEndPoint.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnEndPoint.setDescription("The physical or virtual entity that acts as a source or sink of data in the MG is called an endpoint. Every end point in the MG is assigned a textual name by the MG.")
_CXgcpConnCallId_Type = SnmpAdminString
_CXgcpConnCallId_Object = MibTableColumn
cXgcpConnCallId = _CXgcpConnCallId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 3),
    _CXgcpConnCallId_Type()
)
cXgcpConnCallId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnCallId.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnCallId.setDescription("Call ID associated with this connection. Call ID is a parameter that identifies the call to which this connection belongs to. A call ID is unique within a VMG instance.")
_CXgcpConnLocalUdpPort_Type = CiscoPort
_CXgcpConnLocalUdpPort_Object = MibTableColumn
cXgcpConnLocalUdpPort = _CXgcpConnLocalUdpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 4),
    _CXgcpConnLocalUdpPort_Type()
)
cXgcpConnLocalUdpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnLocalUdpPort.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnLocalUdpPort.setDescription("The local UDP port used for the connection.")
_CXgcpConnRemoteUdpPort_Type = CiscoPort
_CXgcpConnRemoteUdpPort_Object = MibTableColumn
cXgcpConnRemoteUdpPort = _CXgcpConnRemoteUdpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 5),
    _CXgcpConnRemoteUdpPort_Type()
)
cXgcpConnRemoteUdpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnRemoteUdpPort.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnRemoteUdpPort.setDescription("The remote UDP port used for the connection.")


class _CXgcpConnMode_Type(Integer32):
    """Custom type cXgcpConnMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("invalid", 0),
          ("sendOnly", 1),
          ("recvOnly", 2),
          ("sendRecv", 3),
          ("inActive", 4),
          ("loopBack", 5),
          ("contTest", 6),
          ("data", 7),
          ("netwLoop", 8),
          ("netwTest", 9),
          ("conference", 10))
    )


_CXgcpConnMode_Type.__name__ = "Integer32"
_CXgcpConnMode_Object = MibTableColumn
cXgcpConnMode = _CXgcpConnMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 6),
    _CXgcpConnMode_Type()
)
cXgcpConnMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnMode.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnMode.setDescription("Represents possible MG connection modes. invalid - Invalid value for mode sendOnly - The GW should only send packets recvOnly - The GW should only receive packets sendRecv - The GW can send and receive packets inActive - The GW should neither send nor receive packets loopBack - The GW should place the circuit in loopback mode contTest - The GW should place the circuit in test mode data - The GW should use the circuit for network access for data netwLoop - The GW should place the connection in network loopback mode netwTest - The GW should place the connection in network continuity test mode conference - The GW should place the connection in conference mode.")


class _CXgcpConnVccId_Type(Unsigned32):
    """Custom type cXgcpConnVccId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CXgcpConnVccId_Type.__name__ = "Unsigned32"
_CXgcpConnVccId_Object = MibTableColumn
cXgcpConnVccId = _CXgcpConnVccId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 7),
    _CXgcpConnVccId_Type()
)
cXgcpConnVccId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnVccId.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnVccId.setDescription("VCCI used for the VoAAL2 call. The object should have a non-zero value only if the associated call is of VoAAL2 type. For all other calls the value should be '0'.")


class _CXgcpConnChannelId_Type(Unsigned32):
    """Custom type cXgcpConnChannelId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CXgcpConnChannelId_Type.__name__ = "Unsigned32"
_CXgcpConnChannelId_Object = MibTableColumn
cXgcpConnChannelId = _CXgcpConnChannelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 8),
    _CXgcpConnChannelId_Type()
)
cXgcpConnChannelId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnChannelId.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnChannelId.setDescription("CID used for the VoAAL2 call. The object should have a non-zero value only if the associated call is of VoAAL2 type. For all other calls the value should be '0'.")


class _CXgcpConnCallState_Type(Integer32):
    """Custom type cXgcpConnCallState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25)
        )
    )
    namedValues = NamedValues(
        *(("idle", 0),
          ("setting", 1),
          ("connecting", 2),
          ("conferencing", 3),
          ("active", 4),
          ("confDestroying", 5),
          ("disconnecting", 6),
          ("inactive", 7),
          ("voiceConnecting", 8),
          ("voiceActive", 9),
          ("confDissociating", 10),
          ("callLegsDissociated", 11),
          ("hpConnecting", 12),
          ("hpConnected", 13),
          ("hpConferencing", 14),
          ("hpActive", 15),
          ("voipConfDestroy", 16),
          ("erroState", 17),
          ("connectingInactive", 18),
          ("confDestroyingInactive", 19),
          ("confTest", 20),
          ("setupWait", 21),
          ("waitNseSent", 22),
          ("twcActive", 23),
          ("waitState", 24),
          ("handOver", 25))
    )


_CXgcpConnCallState_Type.__name__ = "Integer32"
_CXgcpConnCallState_Object = MibTableColumn
cXgcpConnCallState = _CXgcpConnCallState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 9),
    _CXgcpConnCallState_Type()
)
cXgcpConnCallState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnCallState.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnCallState.setDescription("Represents possible MG call states. idle - Idle setting - Incoming call from PSTN connecting - CRCX message received conferencing - Call connected, await conf active - Conference created confDestroying - Destroying conference disconnecting - Conf destroyed, disconnect call inactive - call in inactive mode voiceConnecting - Creating telephony call leg only voiceActive - Telephony call leg created confDissociating - Destroying conf callLegsDissociated - Conf destroyed hpConnecting - connecting TDM hair-pin call leg hpConnected - one HP call leg connected hpConferencing - Conferencing TDM Hairpin call leg hpActive - TDM hair-pinning active state voipConfDestroy - Conf destroyed, make HP call erroState - call in error state connectingInactive - creating inactive connection confDestroyingInactive - conf destroy inactive conn confTest - AAL2/IP continuity test setupWait - Waiting for setup information waitNseSent - Wait for NSE event to be sent twcActive - TWC call active waitState - App is waiting for call control handOver - App is grabbing back the control")


class _CXgcpConnCodec_Type(Integer32):
    """Custom type cXgcpConnCodec based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              128,
              129,
              130,
              131,
              132,
              133,
              134,
              135,
              200)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 0),
          ("g711ulaw", 1),
          ("g711alaw", 2),
          ("g726k32", 3),
          ("g726k24", 4),
          ("g726k16", 5),
          ("g729", 6),
          ("g729a", 7),
          ("g729b", 8),
          ("g729bLowComp", 9),
          ("g728", 10),
          ("g723", 11),
          ("g7231HighRate", 12),
          ("g7231aHighRate", 13),
          ("g7231LowRate", 14),
          ("g7231aLowRate", 15),
          ("gsmFullRate", 16),
          ("gsmHalfRate", 17),
          ("gsmEnhancedFullRate", 18),
          ("gsmEnhancedHalfRate", 19),
          ("g729ab", 20),
          ("clearChannel", 128),
          ("nse", 129),
          ("xnse", 130),
          ("nte", 131),
          ("t38", 132),
          ("modemRelay", 133),
          ("mdsteModemRelay", 134),
          ("sse", 135),
          ("codecUnknown", 200))
    )


_CXgcpConnCodec_Type.__name__ = "Integer32"
_CXgcpConnCodec_Object = MibTableColumn
cXgcpConnCodec = _CXgcpConnCodec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 10),
    _CXgcpConnCodec_Type()
)
cXgcpConnCodec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnCodec.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnCodec.setReference("RFC-3551")
if mibBuilder.loadTexts:
    cXgcpConnCodec.setDescription("Specifies the codec type to be used with the Call. The following codec types are defined: notApplicable - no Codec Type is defined g711ulaw - G.711 mu-law g711alaw - G.711 A-law g726k32 - G.726 32K g726k24 - G.726 24K g726k16 - G.726 16K g729 - G.729 g729a - G.729-A g729b - G.729-B g729bLowComp - G.729-B Low Complexity g728 - G.728 g723 - G.723 g7231HighRate - G.723.1 High Rate g7231aHighRate - G.723.1 Annex A High Rate g7231LowRate - G.723.1 Low Rate g7231aLowRate - G.723.1 Annex A Low Rate gsmFullRate - GSM full rate gsmHalfRate - GSM half rate gsmEnhancedFullRate - GSM enhanced full rate gsmEnhancedHalfRate - GSM enhanced half rate g729ab - G.729-A-B. clearChannel - Nx64 clear channel nse - For NSE xnse - For X-NSE nte - For telephone-event t38 - T-38 modemRelay - Modem Relay mdsteModemRelay - For X+mdste sse - For SSE codecUnknown - Unknown Codec")
_CXgcpConnLastSuccEvent_Type = CXgcpCallEvent
_CXgcpConnLastSuccEvent_Object = MibTableColumn
cXgcpConnLastSuccEvent = _CXgcpConnLastSuccEvent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 11),
    _CXgcpConnLastSuccEvent_Type()
)
cXgcpConnLastSuccEvent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnLastSuccEvent.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnLastSuccEvent.setDescription("A call event is defined as something that happens to a call at a given time. This object contains the latest MG call event that was successful.")
_CXgcpConnLastSuccIntEvent_Type = CXgcpCallEvent
_CXgcpConnLastSuccIntEvent_Object = MibTableColumn
cXgcpConnLastSuccIntEvent = _CXgcpConnLastSuccIntEvent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 12),
    _CXgcpConnLastSuccIntEvent_Type()
)
cXgcpConnLastSuccIntEvent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnLastSuccIntEvent.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnLastSuccIntEvent.setDescription("This object contains the latest MG internal call event that was successful.")
_CXgcpConnLastFailedEvent_Type = CXgcpCallEvent
_CXgcpConnLastFailedEvent_Object = MibTableColumn
cXgcpConnLastFailedEvent = _CXgcpConnLastFailedEvent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 13),
    _CXgcpConnLastFailedEvent_Type()
)
cXgcpConnLastFailedEvent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnLastFailedEvent.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnLastFailedEvent.setDescription("This object contains the latest MG call event that was failed.")
_CXgcpConnLastReqEvent_Type = CXgcpCallEvent
_CXgcpConnLastReqEvent_Object = MibTableColumn
cXgcpConnLastReqEvent = _CXgcpConnLastReqEvent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 14),
    _CXgcpConnLastReqEvent_Type()
)
cXgcpConnLastReqEvent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnLastReqEvent.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnLastReqEvent.setDescription("This object contains the latest requested MG call event.")


class _CXgcpConnEventResult_Type(Integer32):
    """Custom type cXgcpConnEventResult based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              30,
              31,
              32,
              33,
              34,
              35,
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              50,
              51,
              52,
              53,
              54,
              55,
              60,
              61,
              62,
              63,
              64,
              65,
              66,
              67,
              68,
              69,
              70,
              71,
              72,
              73,
              74,
              75,
              76,
              77,
              78,
              90,
              91,
              92,
              93,
              94,
              95,
              96,
              97,
              98,
              100,
              101,
              102,
              103,
              104,
              105,
              106,
              107,
              108,
              109,
              110,
              111,
              112,
              115,
              120,
              130,
              131,
              132,
              133,
              140,
              141,
              142,
              143,
              144,
              145,
              146)
        )
    )
    namedValues = NamedValues(
        *(("normalOk", 0),
          ("invalidOk", 1),
          ("callRecordReleased", 2),
          ("invalidCallId", 10),
          ("invalidConnId", 11),
          ("duplicatedMsg", 12),
          ("ackFailure", 13),
          ("deleteFailure", 14),
          ("createAckFailure", 15),
          ("createAckMissing", 16),
          ("deleteAckFailure", 17),
          ("notifyFailure", 18),
          ("invalidState", 19),
          ("invalidProtocolVer", 20),
          ("tgwDown", 30),
          ("tgwNotReady", 31),
          ("callVdbFailure", 32),
          ("prevRtpPortLocked", 33),
          ("connRecordMissing", 34),
          ("endPointNotRdy", 35),
          ("memResourceError", 36),
          ("callCacFailure", 37),
          ("confRsrcError", 38),
          ("gwRsrcNotAvailable", 39),
          ("reqEventFailure", 40),
          ("invalidCcapiEvent", 41),
          ("ignoreCcapiEvent", 42),
          ("signalFailure", 50),
          ("abnormalOnhook", 51),
          ("invalidOffhook", 52),
          ("invalidCot", 53),
          ("cotFailure", 54),
          ("cotDisableFailure", 55),
          ("callSetupReqFailure", 60),
          ("callSetupIndFailure", 61),
          ("callContextFailure", 62),
          ("callPeerFailure", 63),
          ("callVoxCallFailure", 64),
          ("callVoipCallFailure", 65),
          ("callDiscFailure", 66),
          ("callModifyFailure", 67),
          ("callAlertFailure", 68),
          ("callDeleteFailure", 69),
          ("callUnknownFeature", 70),
          ("upSupportedCodec", 71),
          ("noDigitMap", 72),
          ("ignoreDigit", 73),
          ("digitsOverflow", 74),
          ("digitsNotifyFailure", 75),
          ("codecNotMatched", 76),
          ("invalidConnMode", 77),
          ("glare", 78),
          ("peerMissing", 90),
          ("peerNotReady", 91),
          ("peerInWrongState", 92),
          ("peerDisconnectFailure", 93),
          ("noConferenceId", 94),
          ("confCreateFailure", 95),
          ("confDestroyFailure", 96),
          ("unknownConnType", 97),
          ("invalidEndpoint", 98),
          ("invalidNseEvent", 100),
          ("nseRcvdOnWrongLeg", 101),
          ("sendNseFailure", 102),
          ("playToneFailure", 103),
          ("codecSpecInError", 104),
          ("mediaSpecUpsupported", 105),
          ("mediaChangeFail", 106),
          ("invalidNsePayload", 107),
          ("nsePayloadNotAvail", 108),
          ("embMdcxError", 109),
          ("mdcxLeg1Error", 110),
          ("mdcxLeg2Error", 111),
          ("deferMsg", 112),
          ("transError", 115),
          ("discOnWrongLeg", 120),
          ("invalidNteEvent", 130),
          ("notEnabledNteEvent", 131),
          ("nteEventExecuteFail", 132),
          ("sendNteFailure", 133),
          ("invalidSsePayload", 140),
          ("ssePayloadNotAvailable", 141),
          ("invalidModemRelayParam", 142),
          ("modemRelayNotSupported", 143),
          ("invalidXcapXcpar", 144),
          ("invalidSprtPayload", 145),
          ("sprtPayloadNotAvailable", 146))
    )


_CXgcpConnEventResult_Type.__name__ = "Integer32"
_CXgcpConnEventResult_Object = MibTableColumn
cXgcpConnEventResult = _CXgcpConnEventResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 15),
    _CXgcpConnEventResult_Type()
)
cXgcpConnEventResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnEventResult.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnEventResult.setDescription("Represents possible MG call event results. normalOk - Normal event processed OK invalidOk - Invalid event processed OK callRecordReleased - The call record is released invalidCallId - TGW find invalid call id invalidConnId - TGW find invalid connection id duplicatedMsg - TGW find duplicated sgcp msg ackFailure - TGW can't send sgcp ack msg deleteFailure - TGW can't send sgcp delete msg createAckFailure - TGW can't send create ack msg createAckMissing - TGW did't send sgcp ack msg deleteAckFailure - TGW can't send delete ack msg notifyFailure - TGW can't send sgcp notify msg invalidState - TGW find event in wrong state invalidProtocolVer - GW finds protocl ver. not supported tgwDown - TGW in graceful shutdown mode tgwNotReady - TGW not ready for the event callVdbFailure - TGW can't obtain the vdbptr prevRtpPortLocked - TGW find previous rtp port locked connRecordMissing - TGW can't find conn record endPointNotRdy - TGW not ready for the event memResourceError - TGW has transient mem alloc err callCacFailure - GW does not have the bandwidth confRsrcError - GW cannot get conf resource gwRsrcNotAvailable - GW does not have available resource reqEventFailure - TGW can't handle requested event invalidCcapiEvent - TGW can't handle the ccapi event ignoreCcapiEvent - TGW will ignore the ccapi event signalFailure - TGW can't handle the signal abnormalOnhook - TGW find abnormal onhook invalidOffhook - TGW find invalid offhook invalidCot - TGW find invalid cot cotFailure - TGW failed to do COT cotDisableFailure - TGW failed to disable COT callSetupReqFailure - TGW can't setup call request callSetupIndFailure - TGW can't handle call indication callContextFailure - TGW can't setup the context callPeerFailure - TGW can't setup the peer callVoxCallFailure - TGW can't setup the voip/voaal2 call callVoipCallFailure - TGW can't setup the voip call callDiscFailure - TGW can't disconnect the call callModifyFailure - TGW can't modify the call parm callAlertFailure - TGW can't alert the call callDeleteFailure - TGW can't delete the call callUnknownFeature - TGW can't handle unknow feature upSupportedCodec - TGW find unsupported codec noDigitMap - TGW can't find the digit map ignoreDigit - TGW can't process the digits digitsOverflow - TGW can't handle too many digits digitsNotifyFailure - TGW can't send the digits out codecNotMatched - TGW codec doesn't match rmt TGW invalidConnMode - TGW can't understand con mode glare - GW encountered a glare condition peerMissing - TGW find not find the peer peerNotReady - TGW find peer not ready peerInWrongState - TGW find the peer in wrong state peerDisconnectFailure - TGW can't disconnect the peer noConferenceId - TGW can't find the conference ID confCreateFailure - TGW can't create conference confDestroyFailure - TGW can't destroy conference unknownConnType - TGW can't handle the con type invalidEndpoint - TGW can't connect to endpoint invalidNseEvent - Invalid NSE event nseRcvdOnWrongLeg - The NSE events come to a wrong leg sendNseFailure - Cannot send an NSE event playToneFailure - Cannot play NSE-requested tone codecSpecInError - Codec list provided in error mediaSpecUpsupported - Media specified not supported mediaChangeFail - Media change failed invalidNsePayload - Invalid payload type in SDP nsePayloadNotAvail - Specified NSE payload not free embMdcxError - Emb modify connection error mdcxLeg1Error - Modify connection leg1 error mdcxLeg2Error - Modify connection leg2 error deferMsg - For deferring events transError - TGW endpoint in transition state discOnWrongLeg - Disconnection on wrong call leg invalidNteEvent - Invalid NTE event notEnabledNteEvent - The NTE event has not been enabled for use nteEventExecuteFail - NTE execution failed sendNteFailure - Cannot send an NTE event invalidSsePayload - Invalid SSE payload ssePayloadNotAvailable - SSE payload is not available invalidModemRelayParam - Invalid Modem Relay Param modemRelayNotSupported - Modem Relay not supported in endpt invalidXcapXcpar - Invalid X-Cap or X-Cpar in SDP invalidSprtPayload - Invalid SPRT payload sprtPayloadNotAvailable - SPRT payload is not available")


class _CXgcpConnEncrSuite_Type(Integer32):
    """Custom type cXgcpConnEncrSuite based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("aes128Cm", 1))
    )


_CXgcpConnEncrSuite_Type.__name__ = "Integer32"
_CXgcpConnEncrSuite_Object = MibTableColumn
cXgcpConnEncrSuite = _CXgcpConnEncrSuite_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 1, 4, 1, 1, 16),
    _CXgcpConnEncrSuite_Type()
)
cXgcpConnEncrSuite.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXgcpConnEncrSuite.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnEncrSuite.setDescription("Specifies what type of encryption suite is used to encode the information sent through this connection. none - No Encryption suite is used aes128Cm - AES-128 countermode encryption suite is used.")
_CXgcpMIBConformance_ObjectIdentity = ObjectIdentity
cXgcpMIBConformance = _CXgcpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2)
)
_CXgcpMIBCompliances_ObjectIdentity = ObjectIdentity
cXgcpMIBCompliances = _CXgcpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 1)
)
_CXgcpMIBGroups_ObjectIdentity = ObjectIdentity
cXgcpMIBGroups = _CXgcpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 2)
)

# Managed Objects groups

cXgcpMgcConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 2, 1)
)
cXgcpMgcConfigGroup.setObjects(
      *(("CISCO-XGCP-MIB", "cXgcpMgcConfigMgcGrpNum"),
        ("CISCO-XGCP-MIB", "cXgcpMgcConfigAddress"),
        ("CISCO-XGCP-MIB", "cXgcpMgcConfigAddrType"),
        ("CISCO-XGCP-MIB", "cXgcpMgcConfigProtocolIndex"),
        ("CISCO-XGCP-MIB", "cXgcpMgcConfigGatewayUdpPort"))
)
if mibBuilder.loadTexts:
    cXgcpMgcConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMgcConfigGroup.setDescription("This group contains the MGC objects for SGCP/MGCP that the MG connects to.")

cXgcpMediaGwGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 2, 2)
)
cXgcpMediaGwGroup.setObjects(
      *(("CISCO-XGCP-MIB", "cXgcpMediaGwRequestTimeOut"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwRequestRetries"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwRequestRetryMethod"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwMaxExpTimeout"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwRestartMwd"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwRestartDelay"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwDefaultPackage"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwSupportedPackages"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwSimpleSdpEnabled"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwAckSdpEnabled"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwUndottedNotation"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwQuarantineProcess"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwQuarantineLoop"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwQuarantinePersist"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwPiggybackMsg"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwMaxMsgSize"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwLastFailMgcAddrType"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwLastFailMgcAddr"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwDtmfRelay"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwCaleaEnabled"))
)
if mibBuilder.loadTexts:
    cXgcpMediaGwGroup.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwGroup.setDescription("This group contains core objects for SGCP/MGCP on the MG.")

cXgcpMsgStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 2, 3)
)
cXgcpMsgStatsGroup.setObjects(
      *(("CISCO-XGCP-MIB", "cXgcpMsgStatsMgcIPAddressType"),
        ("CISCO-XGCP-MIB", "cXgcpMsgStatsMgcIPAddress"),
        ("CISCO-XGCP-MIB", "cXgcpMsgStatsSuccessMessages"),
        ("CISCO-XGCP-MIB", "cXgcpMsgStatsFailMessages"),
        ("CISCO-XGCP-MIB", "cXgcpMsgStatsIncompleteMessages"))
)
if mibBuilder.loadTexts:
    cXgcpMsgStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMsgStatsGroup.setDescription("This group contains statistics objects for SGCP/MGCP on the MGC and the MG.")

cXgcpMediaGwGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 2, 4)
)
cXgcpMediaGwGroupSup1.setObjects(
      *(("CISCO-XGCP-MIB", "cXgcpMediaGwConfiguredPackages"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwConnOosRsipBehavior"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwLongDurTimer"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwProfile"))
)
if mibBuilder.loadTexts:
    cXgcpMediaGwGroupSup1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cXgcpMediaGwGroupSup1.setDescription("This group contains supplimentary objects for XGCP extended provisioning in the MG.")

cXgcpMediaGwGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 2, 5)
)
cXgcpMediaGwGroupSup2.setObjects(
      *(("CISCO-XGCP-MIB", "cXgcpMediaGwConfiguredPackages"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwConnOosRsipBehavior"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwLongDurTimer"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwProfile"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwAnnexabSdpEnabled"))
)
if mibBuilder.loadTexts:
    cXgcpMediaGwGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpMediaGwGroupSup2.setDescription("This group contains supplimentary objects for XGCP extended provisioning in the MG.")

cXgcpStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 2, 6)
)
cXgcpStatsGroup.setObjects(
      *(("CISCO-XGCP-MIB", "cXgcpStatsUdpRxPkts"),
        ("CISCO-XGCP-MIB", "cXgcpStatsUdpTxPkts"),
        ("CISCO-XGCP-MIB", "cXgcpStatsUnRecRxPkts"),
        ("CISCO-XGCP-MIB", "cXgcpStatsMsgParsingErrors"),
        ("CISCO-XGCP-MIB", "cXgcpStatsDupAckTxMsgs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsInvalidVerCount"),
        ("CISCO-XGCP-MIB", "cXgcpStatsUnknownMgcRxPkts"),
        ("CISCO-XGCP-MIB", "cXgcpStatsAckTxMsgs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsNackTxMsgs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsAckRxMsgs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsNackRxMsgs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxCrcxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxSuccCrcxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxFailCrcxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxDlcxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxSuccDlcxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxFailDlcxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsTxDlcxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsTxSuccDlcxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsTxFailDlcxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxMdcxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxSuccMdcxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxFailMdcxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxRqnts"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxSuccRqnts"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxFailRqnts"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxAucxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxSuccAucxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxFailAucxs"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxAueps"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxSuccAueps"),
        ("CISCO-XGCP-MIB", "cXgcpStatsRxFailAueps"),
        ("CISCO-XGCP-MIB", "cXgcpStatsTxRsips"),
        ("CISCO-XGCP-MIB", "cXgcpStatsTxSuccRsips"),
        ("CISCO-XGCP-MIB", "cXgcpStatsTxFailRsips"),
        ("CISCO-XGCP-MIB", "cXgcpStatsTxNotifies"),
        ("CISCO-XGCP-MIB", "cXgcpStatsTxSuccNotifies"),
        ("CISCO-XGCP-MIB", "cXgcpStatsTxFailNotifies"))
)
if mibBuilder.loadTexts:
    cXgcpStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpStatsGroup.setDescription("This group contains the received and transmitted network messages for every virtual MG present in the managed system. ")

cXgcpConnectionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 2, 7)
)
cXgcpConnectionGroup.setObjects(
      *(("CISCO-XGCP-MIB", "cXgcpConnEndPoint"),
        ("CISCO-XGCP-MIB", "cXgcpConnCallId"),
        ("CISCO-XGCP-MIB", "cXgcpConnLocalUdpPort"),
        ("CISCO-XGCP-MIB", "cXgcpConnRemoteUdpPort"),
        ("CISCO-XGCP-MIB", "cXgcpConnMode"),
        ("CISCO-XGCP-MIB", "cXgcpConnVccId"),
        ("CISCO-XGCP-MIB", "cXgcpConnChannelId"),
        ("CISCO-XGCP-MIB", "cXgcpConnCallState"),
        ("CISCO-XGCP-MIB", "cXgcpConnCodec"),
        ("CISCO-XGCP-MIB", "cXgcpConnLastSuccEvent"),
        ("CISCO-XGCP-MIB", "cXgcpConnLastSuccIntEvent"),
        ("CISCO-XGCP-MIB", "cXgcpConnLastFailedEvent"),
        ("CISCO-XGCP-MIB", "cXgcpConnLastReqEvent"),
        ("CISCO-XGCP-MIB", "cXgcpConnEventResult"),
        ("CISCO-XGCP-MIB", "cXgcpConnEncrSuite"))
)
if mibBuilder.loadTexts:
    cXgcpConnectionGroup.setStatus("current")
if mibBuilder.loadTexts:
    cXgcpConnectionGroup.setDescription("This group contains active connections information that are controlled by the Gateway Control Protocol. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoXgcpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 1, 1)
)
ciscoXgcpMIBCompliance.setObjects(
      *(("CISCO-XGCP-MIB", "cXgcpMgcConfigGroup"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwGroup"),
        ("CISCO-XGCP-MIB", "cXgcpMsgStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoXgcpMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoXgcpMIBCompliance.setDescription("The compliance statement for the SNMPv2 entities which implement XGCP. This has been replaced by ciscoXgcpMIBComplianceRev1. ")

ciscoXgcpMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 1, 2)
)
ciscoXgcpMIBComplianceRev1.setObjects(
      *(("CISCO-XGCP-MIB", "cXgcpMgcConfigGroup"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwGroup"),
        ("CISCO-XGCP-MIB", "cXgcpMsgStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoXgcpMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoXgcpMIBComplianceRev1.setDescription("The compliance statement for the SNMPv2 entities which implement CISCO-XGCP-MIB. ")

ciscoXgcpMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 1, 3)
)
ciscoXgcpMIBComplianceRev2.setObjects(
      *(("CISCO-XGCP-MIB", "cXgcpMgcConfigGroup"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwGroup"),
        ("CISCO-XGCP-MIB", "cXgcpMsgStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoXgcpMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoXgcpMIBComplianceRev2.setDescription("The compliance statement for the SNMPv2 entities which implement CISCO-XGCP-MIB. ")

ciscoXgcpMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 318, 2, 1, 4)
)
ciscoXgcpMIBComplianceRev3.setObjects(
      *(("CISCO-XGCP-MIB", "cXgcpMgcConfigGroup"),
        ("CISCO-XGCP-MIB", "cXgcpMediaGwGroup"),
        ("CISCO-XGCP-MIB", "cXgcpMsgStatsGroup"),
        ("CISCO-XGCP-MIB", "cXgcpStatsGroup"),
        ("CISCO-XGCP-MIB", "cXgcpConnectionGroup"))
)
if mibBuilder.loadTexts:
    ciscoXgcpMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoXgcpMIBComplianceRev3.setDescription("The compliance statement for the SNMPv2 entities which implement CISCO-XGCP-MIB. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-XGCP-MIB",
    **{"CXgcpRetryMethod": CXgcpRetryMethod,
       "CXgcpCallEvent": CXgcpCallEvent,
       "ciscoXgcpMIB": ciscoXgcpMIB,
       "cXgcpNotifications": cXgcpNotifications,
       "cXgcpObjects": cXgcpObjects,
       "cXgcpMgcCfg": cXgcpMgcCfg,
       "cXgcpMgcConfigTable": cXgcpMgcConfigTable,
       "cXgcpMgcConfigEntry": cXgcpMgcConfigEntry,
       "cXgcpMgcConfigMgcGrpNum": cXgcpMgcConfigMgcGrpNum,
       "cXgcpMgcConfigAddrType": cXgcpMgcConfigAddrType,
       "cXgcpMgcConfigAddress": cXgcpMgcConfigAddress,
       "cXgcpMgcConfigProtocolIndex": cXgcpMgcConfigProtocolIndex,
       "cXgcpMgcConfigGatewayUdpPort": cXgcpMgcConfigGatewayUdpPort,
       "cXgcpMediaGw": cXgcpMediaGw,
       "cXgcpMediaGwTable": cXgcpMediaGwTable,
       "cXgcpMediaGwEntry": cXgcpMediaGwEntry,
       "cXgcpMediaGwRequestTimeOut": cXgcpMediaGwRequestTimeOut,
       "cXgcpMediaGwRequestRetries": cXgcpMediaGwRequestRetries,
       "cXgcpMediaGwRequestRetryMethod": cXgcpMediaGwRequestRetryMethod,
       "cXgcpMediaGwMaxExpTimeout": cXgcpMediaGwMaxExpTimeout,
       "cXgcpMediaGwRestartMwd": cXgcpMediaGwRestartMwd,
       "cXgcpMediaGwRestartDelay": cXgcpMediaGwRestartDelay,
       "cXgcpMediaGwDefaultPackage": cXgcpMediaGwDefaultPackage,
       "cXgcpMediaGwSupportedPackages": cXgcpMediaGwSupportedPackages,
       "cXgcpMediaGwSimpleSdpEnabled": cXgcpMediaGwSimpleSdpEnabled,
       "cXgcpMediaGwAckSdpEnabled": cXgcpMediaGwAckSdpEnabled,
       "cXgcpMediaGwUndottedNotation": cXgcpMediaGwUndottedNotation,
       "cXgcpMediaGwQuarantineProcess": cXgcpMediaGwQuarantineProcess,
       "cXgcpMediaGwQuarantineLoop": cXgcpMediaGwQuarantineLoop,
       "cXgcpMediaGwQuarantinePersist": cXgcpMediaGwQuarantinePersist,
       "cXgcpMediaGwPiggybackMsg": cXgcpMediaGwPiggybackMsg,
       "cXgcpMediaGwMaxMsgSize": cXgcpMediaGwMaxMsgSize,
       "cXgcpMediaGwLastFailMgcAddrType": cXgcpMediaGwLastFailMgcAddrType,
       "cXgcpMediaGwLastFailMgcAddr": cXgcpMediaGwLastFailMgcAddr,
       "cXgcpMediaGwDtmfRelay": cXgcpMediaGwDtmfRelay,
       "cXgcpMediaGwCaleaEnabled": cXgcpMediaGwCaleaEnabled,
       "cXgcpMediaGwConfiguredPackages": cXgcpMediaGwConfiguredPackages,
       "cXgcpMediaGwConnOosRsipBehavior": cXgcpMediaGwConnOosRsipBehavior,
       "cXgcpMediaGwLongDurTimer": cXgcpMediaGwLongDurTimer,
       "cXgcpMediaGwProfile": cXgcpMediaGwProfile,
       "cXgcpMediaGwAnnexabSdpEnabled": cXgcpMediaGwAnnexabSdpEnabled,
       "cXgcpStats": cXgcpStats,
       "cXgcpMsgStatsTable": cXgcpMsgStatsTable,
       "cXgcpMsgStatsEntry": cXgcpMsgStatsEntry,
       "cXgcpMsgStatsIndex": cXgcpMsgStatsIndex,
       "cXgcpMsgStatsMgcIPAddressType": cXgcpMsgStatsMgcIPAddressType,
       "cXgcpMsgStatsMgcIPAddress": cXgcpMsgStatsMgcIPAddress,
       "cXgcpMsgStatsSuccessMessages": cXgcpMsgStatsSuccessMessages,
       "cXgcpMsgStatsFailMessages": cXgcpMsgStatsFailMessages,
       "cXgcpMsgStatsIncompleteMessages": cXgcpMsgStatsIncompleteMessages,
       "cXgcpStatsTable": cXgcpStatsTable,
       "cXgcpStatsEntry": cXgcpStatsEntry,
       "cXgcpStatsUdpRxPkts": cXgcpStatsUdpRxPkts,
       "cXgcpStatsUdpTxPkts": cXgcpStatsUdpTxPkts,
       "cXgcpStatsUnRecRxPkts": cXgcpStatsUnRecRxPkts,
       "cXgcpStatsMsgParsingErrors": cXgcpStatsMsgParsingErrors,
       "cXgcpStatsDupAckTxMsgs": cXgcpStatsDupAckTxMsgs,
       "cXgcpStatsInvalidVerCount": cXgcpStatsInvalidVerCount,
       "cXgcpStatsUnknownMgcRxPkts": cXgcpStatsUnknownMgcRxPkts,
       "cXgcpStatsAckTxMsgs": cXgcpStatsAckTxMsgs,
       "cXgcpStatsNackTxMsgs": cXgcpStatsNackTxMsgs,
       "cXgcpStatsAckRxMsgs": cXgcpStatsAckRxMsgs,
       "cXgcpStatsNackRxMsgs": cXgcpStatsNackRxMsgs,
       "cXgcpStatsRxCrcxs": cXgcpStatsRxCrcxs,
       "cXgcpStatsRxSuccCrcxs": cXgcpStatsRxSuccCrcxs,
       "cXgcpStatsRxFailCrcxs": cXgcpStatsRxFailCrcxs,
       "cXgcpStatsRxDlcxs": cXgcpStatsRxDlcxs,
       "cXgcpStatsRxSuccDlcxs": cXgcpStatsRxSuccDlcxs,
       "cXgcpStatsRxFailDlcxs": cXgcpStatsRxFailDlcxs,
       "cXgcpStatsTxDlcxs": cXgcpStatsTxDlcxs,
       "cXgcpStatsTxSuccDlcxs": cXgcpStatsTxSuccDlcxs,
       "cXgcpStatsTxFailDlcxs": cXgcpStatsTxFailDlcxs,
       "cXgcpStatsRxMdcxs": cXgcpStatsRxMdcxs,
       "cXgcpStatsRxSuccMdcxs": cXgcpStatsRxSuccMdcxs,
       "cXgcpStatsRxFailMdcxs": cXgcpStatsRxFailMdcxs,
       "cXgcpStatsRxRqnts": cXgcpStatsRxRqnts,
       "cXgcpStatsRxSuccRqnts": cXgcpStatsRxSuccRqnts,
       "cXgcpStatsRxFailRqnts": cXgcpStatsRxFailRqnts,
       "cXgcpStatsRxAucxs": cXgcpStatsRxAucxs,
       "cXgcpStatsRxSuccAucxs": cXgcpStatsRxSuccAucxs,
       "cXgcpStatsRxFailAucxs": cXgcpStatsRxFailAucxs,
       "cXgcpStatsRxAueps": cXgcpStatsRxAueps,
       "cXgcpStatsRxSuccAueps": cXgcpStatsRxSuccAueps,
       "cXgcpStatsRxFailAueps": cXgcpStatsRxFailAueps,
       "cXgcpStatsTxRsips": cXgcpStatsTxRsips,
       "cXgcpStatsTxSuccRsips": cXgcpStatsTxSuccRsips,
       "cXgcpStatsTxFailRsips": cXgcpStatsTxFailRsips,
       "cXgcpStatsTxNotifies": cXgcpStatsTxNotifies,
       "cXgcpStatsTxSuccNotifies": cXgcpStatsTxSuccNotifies,
       "cXgcpStatsTxFailNotifies": cXgcpStatsTxFailNotifies,
       "cXgcpConnection": cXgcpConnection,
       "cXgcpConnectionTable": cXgcpConnectionTable,
       "cXgcpConnectionEntry": cXgcpConnectionEntry,
       "cXgcpConnId": cXgcpConnId,
       "cXgcpConnEndPoint": cXgcpConnEndPoint,
       "cXgcpConnCallId": cXgcpConnCallId,
       "cXgcpConnLocalUdpPort": cXgcpConnLocalUdpPort,
       "cXgcpConnRemoteUdpPort": cXgcpConnRemoteUdpPort,
       "cXgcpConnMode": cXgcpConnMode,
       "cXgcpConnVccId": cXgcpConnVccId,
       "cXgcpConnChannelId": cXgcpConnChannelId,
       "cXgcpConnCallState": cXgcpConnCallState,
       "cXgcpConnCodec": cXgcpConnCodec,
       "cXgcpConnLastSuccEvent": cXgcpConnLastSuccEvent,
       "cXgcpConnLastSuccIntEvent": cXgcpConnLastSuccIntEvent,
       "cXgcpConnLastFailedEvent": cXgcpConnLastFailedEvent,
       "cXgcpConnLastReqEvent": cXgcpConnLastReqEvent,
       "cXgcpConnEventResult": cXgcpConnEventResult,
       "cXgcpConnEncrSuite": cXgcpConnEncrSuite,
       "cXgcpMIBConformance": cXgcpMIBConformance,
       "cXgcpMIBCompliances": cXgcpMIBCompliances,
       "ciscoXgcpMIBCompliance": ciscoXgcpMIBCompliance,
       "ciscoXgcpMIBComplianceRev1": ciscoXgcpMIBComplianceRev1,
       "ciscoXgcpMIBComplianceRev2": ciscoXgcpMIBComplianceRev2,
       "ciscoXgcpMIBComplianceRev3": ciscoXgcpMIBComplianceRev3,
       "cXgcpMIBGroups": cXgcpMIBGroups,
       "cXgcpMgcConfigGroup": cXgcpMgcConfigGroup,
       "cXgcpMediaGwGroup": cXgcpMediaGwGroup,
       "cXgcpMsgStatsGroup": cXgcpMsgStatsGroup,
       "cXgcpMediaGwGroupSup1": cXgcpMediaGwGroupSup1,
       "cXgcpMediaGwGroupSup2": cXgcpMediaGwGroupSup2,
       "cXgcpStatsGroup": cXgcpStatsGroup,
       "cXgcpConnectionGroup": cXgcpConnectionGroup}
)
