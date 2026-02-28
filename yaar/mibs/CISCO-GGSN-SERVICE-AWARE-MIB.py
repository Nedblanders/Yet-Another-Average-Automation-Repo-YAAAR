# SNMP MIB module (CISCO-GGSN-SERVICE-AWARE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GGSN-SERVICE-AWARE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:29:48 2026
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

(cGgsnNotifPdpImsi,
 cGgsnNotifPdpMsisdn) = mibBuilder.importSymbols(
    "CISCO-GGSN-MIB",
    "cGgsnNotifPdpImsi",
    "cGgsnNotifPdpMsisdn")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

cGgsnSAMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497)
)
if mibBuilder.loadTexts:
    cGgsnSAMIB.setRevisions(
        ("2010-08-06 00:00",
         "2009-12-16 00:00",
         "2009-09-17 00:00",
         "2008-12-10 00:00",
         "2006-05-04 17:00",
         "2005-10-11 09:00")
    )
if mibBuilder.loadTexts:
    cGgsnSAMIB.setLastUpdated("201008060000Z")
if mibBuilder.loadTexts:
    cGgsnSAMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cGgsnSAMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    cGgsnSAMIB.setDescription("This MIB module manages the service-aware feature of Gateway GPRS Support Node (GGSN). This MIB is an enhancement of the CISCO-GGSN-MIB. There needs to be a tight coupling between GGSN and CSG in order to realize the enhanced GGSN, which is capable of categorizing traffic flowing within a PDP context to different services. An enhanced version of Diameter Credit Control Application (DCCA) will be used for implementing real-time credit control of end users in the IPS framework. The GGSN will act as DCCA client and will interact with DCCA server for quota negotiation and usage reporting. The credit control request (CCR) message is used between DCCA-Client (DCCA-C) and DCCA-Server to request credit authorization for a given service. The credit control request has one mandatory AVP (Attribute Value Pair) called CCR. For a session based credit control several interrogation required, the first, intermediate and final. The first interrogation must be sent before the DCCA-C allows any service event to the user, CCR type is set to INITIAL in this case. When all the granted service units for one unit type are spent by the end user or the validity time is expired the DCCA-C must send a new credit control (CC) request to CC server, this is the intermediate interrogation and the CCR type AVP is set to the value UPDATE. When the end user terminates a service session the DCCA-C must send a final CCR request message to the CC server. The CCR type AVP is set to the FINAL or TERMINATION_REQUSET. CSG will be responsible for categorizing the traffic, quota management activities and usage reporting functions. GGSN will act as a quota server for CSG. A proprietary interface based on GTP' will be used between GGSN and CSG. Acronyms and terms: APN Access Point Name CCA Credit Control Answer CCR Credit Control Request CCFH Credit Control Failure Handling CDR Charging Data Record CLCI Closed Loop Charging Interface CSG Content Service Gateway DCCA Diameter Credit Control Application ETSI European Telecommunications Standards Institute GGSN Gateway GPRS Support Node GPRS General Packet Radio Service GSM Global System for Mobile communication GTP GPRS Tunneling Protocol MS Mobile Station MSISDN Mobile Station ISDN number PDP Packet Data Protocol PLMN Public Land Mobile Network SGSN Serving GPRS support Node SLB Server Load Balancing TFT Traffic Flow Template UMTS Universal Mobile Telecommunications System QS Quota Server UE User Equipment REFERENCE [1] GSM 03.60: Digital cellular telecommunications system (Phase 2+); General Packet Radio Service (GPRS); Service description; Stage 2. V7.1.0 [2] GSM 09.60: Digital cellular telecommunication system (Phase 2+); General Packet Radio Service (GPRS); GPRS Tunnelling Protocol (GTP) across Gn and Gp Interface. V7.3.0 [3] 3GPP; Technical Specification Group Services and System Aspects; QoS Concept and Architecture. 3G TS 23.107 v3.2.0. [4] 3GPP; Technical Specification Group Core Network; General Packet Radio Service(GPRS); GPRS Tunnelling Protocol (GTP) across Gn and Gp Interface (Release 1999). 3G TS 29.060 v3.5.0.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CGgsnCsgPathState(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("down", 0),
          ("up", 1))
    )
    if mibBuilder.loadTexts:
        description = "This data type is used to specify the CSG Path State. CSG path indicates the link between GGSN and configured CSG. Values down/up indicates the state of the link."


# MIB Managed Objects in the order of their OIDs

_CGgsnSAMIBObjects_ObjectIdentity = ObjectIdentity
cGgsnSAMIBObjects = _CGgsnSAMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1)
)
_CGgsnSAStatistics_ObjectIdentity = ObjectIdentity
cGgsnSAStatistics = _CGgsnSAStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1)
)
_CGgsnSACsgStatistics_ObjectIdentity = ObjectIdentity
cGgsnSACsgStatistics = _CGgsnSACsgStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1)
)
_CGgsnSACsgOutboundMsgs_Type = Counter32
_CGgsnSACsgOutboundMsgs_Object = MibScalar
cGgsnSACsgOutboundMsgs = _CGgsnSACsgOutboundMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 1),
    _CGgsnSACsgOutboundMsgs_Type()
)
cGgsnSACsgOutboundMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgOutboundMsgs.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgOutboundMsgs.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnSACsgOutboundMsgs.setDescription("The aggregate number of echo request, echo response, and node alive messages sent. This object is deprecated and replaced by cGgsnSACsgStatsOutboundMsgs object.")
_CGgsnSACsgOutboundOctets_Type = Counter32
_CGgsnSACsgOutboundOctets_Object = MibScalar
cGgsnSACsgOutboundOctets = _CGgsnSACsgOutboundOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 2),
    _CGgsnSACsgOutboundOctets_Type()
)
cGgsnSACsgOutboundOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgOutboundOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgOutboundOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cGgsnSACsgOutboundOctets.setDescription("The aggregate number of echo request, echo response, and node alive messages sent in terms of octets. This object is deprecated and replaced by cGgsnSACsgStatsOutboundOctets.")
_CGgsnSACsgInboundMsgs_Type = Counter32
_CGgsnSACsgInboundMsgs_Object = MibScalar
cGgsnSACsgInboundMsgs = _CGgsnSACsgInboundMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 3),
    _CGgsnSACsgInboundMsgs_Type()
)
cGgsnSACsgInboundMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgInboundMsgs.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgInboundMsgs.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnSACsgInboundMsgs.setDescription("The aggregate number of echo request, echo response, and node alive messages received. This object is deprecated and replaced by cGgsnSACsgStatsInboundMsgs object.")
_CGgsnSACsgInboundOctets_Type = Counter32
_CGgsnSACsgInboundOctets_Object = MibScalar
cGgsnSACsgInboundOctets = _CGgsnSACsgInboundOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 4),
    _CGgsnSACsgInboundOctets_Type()
)
cGgsnSACsgInboundOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgInboundOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgInboundOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cGgsnSACsgInboundOctets.setDescription("The aggregate number of echo request, echo response, and node alive messages received in terms of octets. This object is deprecated and replaced by cGgsnSACsgStatsInboundOctets.")
_CGgsnSACsgServiceAuthReqs_Type = Counter32
_CGgsnSACsgServiceAuthReqs_Object = MibScalar
cGgsnSACsgServiceAuthReqs = _CGgsnSACsgServiceAuthReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 5),
    _CGgsnSACsgServiceAuthReqs_Type()
)
cGgsnSACsgServiceAuthReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgServiceAuthReqs.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgServiceAuthReqs.setDescription("This object indicates the number of requests by the CSG for initial quota grant of a particular category. Currently, the CSG allows only synchronous quota grants (i.e., grants due to explicit requests from it). This object is deprecated and replaced by cGgsnSACsgStatsServiceAuthReqs object.")
_CGgsnSACsgServiceAuthResps_Type = Counter32
_CGgsnSACsgServiceAuthResps_Object = MibScalar
cGgsnSACsgServiceAuthResps = _CGgsnSACsgServiceAuthResps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 6),
    _CGgsnSACsgServiceAuthResps_Type()
)
cGgsnSACsgServiceAuthResps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgServiceAuthResps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgServiceAuthResps.setDescription("This object indicates the number of responses given to the CSG for service authorization requests. This object is deprecated and replaced by cGgsnSACsgStatsServiceAuthResps.")
_CGgsnSACsgServiceReAuthReqs_Type = Counter32
_CGgsnSACsgServiceReAuthReqs_Object = MibScalar
cGgsnSACsgServiceReAuthReqs = _CGgsnSACsgServiceReAuthReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 7),
    _CGgsnSACsgServiceReAuthReqs_Type()
)
cGgsnSACsgServiceReAuthReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgServiceReAuthReqs.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgServiceReAuthReqs.setDescription("This object indicates the number of service re-authorization requests by the CSG for a category verification. This object is deprecated and replaced by cGgsnSACsgStatsServiceReAuthReqs.")
_CGgsnSACsgQuotaReturns_Type = Counter32
_CGgsnSACsgQuotaReturns_Object = MibScalar
cGgsnSACsgQuotaReturns = _CGgsnSACsgQuotaReturns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 8),
    _CGgsnSACsgQuotaReturns_Type()
)
cGgsnSACsgQuotaReturns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgQuotaReturns.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgQuotaReturns.setDescription("This object indicates the number of quota return messages by the CSG. The CSG sends quota return message when validity timer expires or there is no response message from the QS. On receipt of quota return message, QS returns the usage of a particular category. This object is deprecated and replaced by cGgsnSACsgStatsQuotaReturns object.")
_CGgsnSACsgQuotaReturnReqs_Type = Counter32
_CGgsnSACsgQuotaReturnReqs_Object = MibScalar
cGgsnSACsgQuotaReturnReqs = _CGgsnSACsgQuotaReturnReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 9),
    _CGgsnSACsgQuotaReturnReqs_Type()
)
cGgsnSACsgQuotaReturnReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgQuotaReturnReqs.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgQuotaReturnReqs.setDescription("This object indicates the number of quota return requests by the QS. QS may send this message to cause CSG to return unused quota for the target service. QS sends the quota return request when the validity timer expires, this in turn triggers the CCR update. The DCCA server grants quota in response to quota return request. This object is deprecated and replaced by cGgsnSACsgStatsQuotaReturnReqs.")
_CGgsnSACsgQuotaPushResps_Type = Counter32
_CGgsnSACsgQuotaPushResps_Object = MibScalar
cGgsnSACsgQuotaPushResps = _CGgsnSACsgQuotaPushResps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 10),
    _CGgsnSACsgQuotaPushResps_Type()
)
cGgsnSACsgQuotaPushResps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgQuotaPushResps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgQuotaPushResps.setDescription("This object indicates the number of quota push responses by the CSG. The purpose of quota push response is mainly to convey session ID to QS, so that QS can save it for subsequent transactions it originates. This object is deprecated and replaced by cGgsnSACsgStatsQuotaReturnAccept object.")
_CGgsnSACsgServiceStopMsgs_Type = Counter32
_CGgsnSACsgServiceStopMsgs_Object = MibScalar
cGgsnSACsgServiceStopMsgs = _CGgsnSACsgServiceStopMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 11),
    _CGgsnSACsgServiceStopMsgs_Type()
)
cGgsnSACsgServiceStopMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgServiceStopMsgs.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgServiceStopMsgs.setDescription("This object indicates the number of service stop messages by the CSG. The following list summarizes the situations under which user is disconnected from the service: - When the CSG removes the user, by a RADIUS Accounting (stop) message, the CSG sends the service stop message for each service for which user had an active session. - When the idle timer on the CSG expires, it will send service stop for the category. - If the QS sends service stop request message. The CSG will report the usage and remaining quota. This object is deprecated and replaced by cGgsnSACsgStatsServiceStopMsgs object.")
_CGgsnSACsgServiceStopReqs_Type = Counter32
_CGgsnSACsgServiceStopReqs_Object = MibScalar
cGgsnSACsgServiceStopReqs = _CGgsnSACsgServiceStopReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 12),
    _CGgsnSACsgServiceStopReqs_Type()
)
cGgsnSACsgServiceStopReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgServiceStopReqs.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgServiceStopReqs.setDescription("This object indicates the number of service stop messages received by the CSG. If following a quota push message and update request from SGSN, GGSN sent a CCR update and received CCA update with terminate category, in this case GGSN will generate service stop request to CSG. This object is deprecated and replaced by cGgsnSACsgStatsServiceStopReqs object.")
_CGgsnSACsgQuotaPushMsgs_Type = Counter32
_CGgsnSACsgQuotaPushMsgs_Object = MibScalar
cGgsnSACsgQuotaPushMsgs = _CGgsnSACsgQuotaPushMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 13),
    _CGgsnSACsgQuotaPushMsgs_Type()
)
cGgsnSACsgQuotaPushMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgQuotaPushMsgs.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgQuotaPushMsgs.setDescription("This object indicates the number of quota push messages sent by the GGSN. GGSN sends the quota push message in the following conditions: - When DCCA server returns non zero quota. - When category is blacklisted or unknown. - When retransmit (Tx) timer, associated with DCCA client, expires. - When credit control not required. This object is deprecated and replaced by cGgsnSACsgStatsQuotaPushMsgs object.")
_CGgsnSACsgQuotaPushRsps_Type = Counter32
_CGgsnSACsgQuotaPushRsps_Object = MibScalar
cGgsnSACsgQuotaPushRsps = _CGgsnSACsgQuotaPushRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 14),
    _CGgsnSACsgQuotaPushRsps_Type()
)
cGgsnSACsgQuotaPushRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgQuotaPushRsps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgQuotaPushRsps.setDescription("This object indicates the number of quota push responses by the CSG. The CSG respond to the quota push with the quota push response. The cause IE in the GTP' header indicates success/failure. The category whose quota is pushed must be statically configured on the CSG. If it is not configured, CSG sends the reject cause 255 in its quota push response. This object is deprecated and replaced by cGgsnSACsgStatsQuotaPushRsps object.")
_CGgsnSACsgGtpAcks_Type = Counter32
_CGgsnSACsgGtpAcks_Object = MibScalar
cGgsnSACsgGtpAcks = _CGgsnSACsgGtpAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 15),
    _CGgsnSACsgGtpAcks_Type()
)
cGgsnSACsgGtpAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgGtpAcks.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSACsgGtpAcks.setDescription("This object indicates the number of GTP' level acknowledgements by the CSG for some requests from the QS (e.g., quota return request and service stop request). The acknowledgements do not contain the user index and service ID TLVs, which are helpful for category lookup. However, they contain the sequence number in the GTP' header that matches with that of the corresponding requests. This object is deprecated and replaced by cGgsnSACsgStatsGtpAcks object.")
_CggsnSACsgStatisticsTable_Object = MibTable
cggsnSACsgStatisticsTable = _CggsnSACsgStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16)
)
if mibBuilder.loadTexts:
    cggsnSACsgStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cggsnSACsgStatisticsTable.setDescription("This table contains the path statistics of each CSG Group on this GGSN.")
_CggsnSACsgStatisticsEntry_Object = MibTableRow
cggsnSACsgStatisticsEntry = _CggsnSACsgStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1)
)
if mibBuilder.loadTexts:
    cggsnSACsgStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cggsnSACsgStatisticsEntry.setDescription("Entry for each CSG path statistics table.")
_CGgsnSACsgStatsOutboundMsgs_Type = Counter32
_CGgsnSACsgStatsOutboundMsgs_Object = MibTableColumn
cGgsnSACsgStatsOutboundMsgs = _CGgsnSACsgStatsOutboundMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 1),
    _CGgsnSACsgStatsOutboundMsgs_Type()
)
cGgsnSACsgStatsOutboundMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsOutboundMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsOutboundMsgs.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsOutboundMsgs.setDescription("The aggregate number of echo request, echo response, and node alive messages sent.")
_CGgsnSACsgStatsOutboundOctets_Type = Counter32
_CGgsnSACsgStatsOutboundOctets_Object = MibTableColumn
cGgsnSACsgStatsOutboundOctets = _CGgsnSACsgStatsOutboundOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 2),
    _CGgsnSACsgStatsOutboundOctets_Type()
)
cGgsnSACsgStatsOutboundOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsOutboundOctets.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsOutboundOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsOutboundOctets.setDescription("The aggregate number of echo request, echo response, and node alive messages sent in terms of octets.")
_CGgsnSACsgStatsInboundMsgs_Type = Counter32
_CGgsnSACsgStatsInboundMsgs_Object = MibTableColumn
cGgsnSACsgStatsInboundMsgs = _CGgsnSACsgStatsInboundMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 3),
    _CGgsnSACsgStatsInboundMsgs_Type()
)
cGgsnSACsgStatsInboundMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsInboundMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsInboundMsgs.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsInboundMsgs.setDescription("The aggregate number of echo request, echo response, and node alive messages received.")
_CGgsnSACsgStatsInboundOctets_Type = Counter32
_CGgsnSACsgStatsInboundOctets_Object = MibTableColumn
cGgsnSACsgStatsInboundOctets = _CGgsnSACsgStatsInboundOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 4),
    _CGgsnSACsgStatsInboundOctets_Type()
)
cGgsnSACsgStatsInboundOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsInboundOctets.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsInboundOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsInboundOctets.setDescription("The aggregate number of echo request, echo response, and node alive messages received in terms of octets.")
_CGgsnSACsgStatsServiceAuthReqs_Type = Counter32
_CGgsnSACsgStatsServiceAuthReqs_Object = MibTableColumn
cGgsnSACsgStatsServiceAuthReqs = _CGgsnSACsgStatsServiceAuthReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 5),
    _CGgsnSACsgStatsServiceAuthReqs_Type()
)
cGgsnSACsgStatsServiceAuthReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsServiceAuthReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsServiceAuthReqs.setDescription("This object indicates the number of requests by the CSG for initial quota grant of a particular category. Currently, the CSG allows only synchronous quota grants (i.e., grants due to explicit requests from it).")
_CGgsnSACsgStatsServiceAuthResps_Type = Counter32
_CGgsnSACsgStatsServiceAuthResps_Object = MibTableColumn
cGgsnSACsgStatsServiceAuthResps = _CGgsnSACsgStatsServiceAuthResps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 6),
    _CGgsnSACsgStatsServiceAuthResps_Type()
)
cGgsnSACsgStatsServiceAuthResps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsServiceAuthResps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsServiceAuthResps.setDescription("This object indicates the number of responses given to the CSG for service authorization requests.")
_CGgsnSACsgStatsServiceReAuthReqs_Type = Counter32
_CGgsnSACsgStatsServiceReAuthReqs_Object = MibTableColumn
cGgsnSACsgStatsServiceReAuthReqs = _CGgsnSACsgStatsServiceReAuthReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 7),
    _CGgsnSACsgStatsServiceReAuthReqs_Type()
)
cGgsnSACsgStatsServiceReAuthReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsServiceReAuthReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsServiceReAuthReqs.setDescription("This object indicates the number of service re-authorization requests by the CSG for a category verification.")
_CGgsnSACsgStatsQuotaReturns_Type = Counter32
_CGgsnSACsgStatsQuotaReturns_Object = MibTableColumn
cGgsnSACsgStatsQuotaReturns = _CGgsnSACsgStatsQuotaReturns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 8),
    _CGgsnSACsgStatsQuotaReturns_Type()
)
cGgsnSACsgStatsQuotaReturns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsQuotaReturns.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsQuotaReturns.setDescription("This object indicates the number of quota return messages by the CSG. The CSG sends quota return message when validity timer expires or there is no response message from the QS. On receipt of quota return message, QS returns the usage of a particular category.")
_CGgsnSACsgStatsQuotaReturnReqs_Type = Counter32
_CGgsnSACsgStatsQuotaReturnReqs_Object = MibTableColumn
cGgsnSACsgStatsQuotaReturnReqs = _CGgsnSACsgStatsQuotaReturnReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 9),
    _CGgsnSACsgStatsQuotaReturnReqs_Type()
)
cGgsnSACsgStatsQuotaReturnReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsQuotaReturnReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsQuotaReturnReqs.setDescription("This object indicates the number of quota return requests by the QS. QS may send this message to cause CSG to return unused quota for the target service. QS sends the quota return request when the validity timer expires, this in turn triggers the CCR update. The DCCA server grants quota in response to quota return request.")
_CGgsnSACsgStatsQuotaReturnAccept_Type = Counter32
_CGgsnSACsgStatsQuotaReturnAccept_Object = MibTableColumn
cGgsnSACsgStatsQuotaReturnAccept = _CGgsnSACsgStatsQuotaReturnAccept_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 10),
    _CGgsnSACsgStatsQuotaReturnAccept_Type()
)
cGgsnSACsgStatsQuotaReturnAccept.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsQuotaReturnAccept.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsQuotaReturnAccept.setDescription("This object indicates the number of quota return responses by the CSG. The purpose of quota return response is mainly to convey session ID to QS, so that QS can save it for subsequent transactions it originates.")
_CGgsnSACsgStatsServiceStopMsgs_Type = Counter32
_CGgsnSACsgStatsServiceStopMsgs_Object = MibTableColumn
cGgsnSACsgStatsServiceStopMsgs = _CGgsnSACsgStatsServiceStopMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 11),
    _CGgsnSACsgStatsServiceStopMsgs_Type()
)
cGgsnSACsgStatsServiceStopMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsServiceStopMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsServiceStopMsgs.setDescription("This object indicates the number of service stop messages by the CSG to QS. The following list summarizes the situations under which user is disconnected from the service: - When the CSG removes the user, by a RADIUS Accounting (stop) message, the CSG sends the service stop message for each service for which user had an active session. - When the idle timer on the CSG expires, it will send service stop for the category. - If the QS sends service stop request message. The CSG will report the usage and remaining quota.")
_CGgsnSACsgStatsServiceStopReqs_Type = Counter32
_CGgsnSACsgStatsServiceStopReqs_Object = MibTableColumn
cGgsnSACsgStatsServiceStopReqs = _CGgsnSACsgStatsServiceStopReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 12),
    _CGgsnSACsgStatsServiceStopReqs_Type()
)
cGgsnSACsgStatsServiceStopReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsServiceStopReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsServiceStopReqs.setDescription("This object indicates the number of service stop messages received by the CSG. If following a quota push message and update request from SGSN, GGSN sent a CCR update and received CCA update with terminate category, in this case GGSN will generate service stop request to CSG.")
_CGgsnSACsgStatsQuotaPushMsgs_Type = Counter32
_CGgsnSACsgStatsQuotaPushMsgs_Object = MibTableColumn
cGgsnSACsgStatsQuotaPushMsgs = _CGgsnSACsgStatsQuotaPushMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 13),
    _CGgsnSACsgStatsQuotaPushMsgs_Type()
)
cGgsnSACsgStatsQuotaPushMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsQuotaPushMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsQuotaPushMsgs.setDescription("This object indicates the number of quota push messages sent by the GGSN. GGSN sends the quota push message in the following conditions: - When DCCA server returns non zero quota. - When category is blacklisted or unknown. - When retransmit (Tx) timer, associated with DCCA client, expires. - When credit control not required.")
_CGgsnSACsgStatsQuotaPushRsps_Type = Counter32
_CGgsnSACsgStatsQuotaPushRsps_Object = MibTableColumn
cGgsnSACsgStatsQuotaPushRsps = _CGgsnSACsgStatsQuotaPushRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 14),
    _CGgsnSACsgStatsQuotaPushRsps_Type()
)
cGgsnSACsgStatsQuotaPushRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsQuotaPushRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsQuotaPushRsps.setDescription("This object indicates the number of quota push responses sent by the CSG. The CSG respond to the quota push message with the quota push response. The cause IE in the GTP header indicates success/failure. The category whose quota is pushed must be statically configured on the CSG. If it is not configured, CSG sends the reject cause 255 in its quota push response.")
_CGgsnSACsgStatsGtpAcks_Type = Counter32
_CGgsnSACsgStatsGtpAcks_Object = MibTableColumn
cGgsnSACsgStatsGtpAcks = _CGgsnSACsgStatsGtpAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 1, 16, 1, 15),
    _CGgsnSACsgStatsGtpAcks_Type()
)
cGgsnSACsgStatsGtpAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsGtpAcks.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgStatsGtpAcks.setDescription("This object indicates the number of GTP's level acknowledgements by the CSG for some requests from the QS (e.g., quota return request and service stop request). The acknowledgements do not contain the user index and service ID TLVs, which are helpful for category lookup. However, they contain the sequence number in the GTP header that matches with that of the corresponding requests.")
_CGgsnSAQuotaServerStatistics_ObjectIdentity = ObjectIdentity
cGgsnSAQuotaServerStatistics = _CGgsnSAQuotaServerStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2)
)
_CGgsnSAQsRcvdRequests_Type = Counter32
_CGgsnSAQsRcvdRequests_Object = MibScalar
cGgsnSAQsRcvdRequests = _CGgsnSAQsRcvdRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 1),
    _CGgsnSAQsRcvdRequests_Type()
)
cGgsnSAQsRcvdRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsRcvdRequests.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsRcvdRequests.setDescription("This object indicates the number of request messages received from the CSG. The counter is incremented when QS receives the messages as listed below: - User profile request. - Service authorization request. - Service re-authorization request. - Content authorization request.")
_CGgsnSAQsRcvdResponses_Type = Counter32
_CGgsnSAQsRcvdResponses_Object = MibScalar
cGgsnSAQsRcvdResponses = _CGgsnSAQsRcvdResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 2),
    _CGgsnSAQsRcvdResponses_Type()
)
cGgsnSAQsRcvdResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsRcvdResponses.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsRcvdResponses.setDescription("This object indicates the number of responses received from the CSG for the corresponding requests.")
_CGgsnSAQsSentRequests_Type = Counter32
_CGgsnSAQsSentRequests_Object = MibScalar
cGgsnSAQsSentRequests = _CGgsnSAQsSentRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 3),
    _CGgsnSAQsSentRequests_Type()
)
cGgsnSAQsSentRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsSentRequests.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsSentRequests.setDescription("This object indicates the number of request messages sent to the CSG. The counter is incremented for every request sent from the QS, like, - Quota return request - Service stop request - User disconnect request.")
_CGgsnSAQsSentResponses_Type = Counter32
_CGgsnSAQsSentResponses_Object = MibScalar
cGgsnSAQsSentResponses = _CGgsnSAQsSentResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 4),
    _CGgsnSAQsSentResponses_Type()
)
cGgsnSAQsSentResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsSentResponses.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsSentResponses.setDescription("This object indicates number of responses sent, for the requests received from CSG. The counter is incremented when QS sends the response, like, - User profile response - Service authorization response - Content authorization response.")
_CGgsnSAQsRcvdPathRequests_Type = Counter32
_CGgsnSAQsRcvdPathRequests_Object = MibScalar
cGgsnSAQsRcvdPathRequests = _CGgsnSAQsRcvdPathRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 5),
    _CGgsnSAQsRcvdPathRequests_Type()
)
cGgsnSAQsRcvdPathRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsRcvdPathRequests.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsRcvdPathRequests.setDescription("This object indicates the number of echo request and node alive request received from the CSG. Both CSG and QS use echoes to detect health of path between them. The CSG sends the real address while sending the request.")
_CGgsnSAQsRcvdPathResponses_Type = Counter32
_CGgsnSAQsRcvdPathResponses_Object = MibScalar
cGgsnSAQsRcvdPathResponses = _CGgsnSAQsRcvdPathResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 6),
    _CGgsnSAQsRcvdPathResponses_Type()
)
cGgsnSAQsRcvdPathResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsRcvdPathResponses.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsRcvdPathResponses.setDescription("This object indicates the number of responses received for path management request messages from QS.")
_CGgsnSAQsSentPathRequests_Type = Counter32
_CGgsnSAQsSentPathRequests_Object = MibScalar
cGgsnSAQsSentPathRequests = _CGgsnSAQsSentPathRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 7),
    _CGgsnSAQsSentPathRequests_Type()
)
cGgsnSAQsSentPathRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsSentPathRequests.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsSentPathRequests.setDescription("This object indicates the number of echo request messages sent by the QS, to check the health of the path between QS and CSG.")
_CGgsnSAQsSentPathResponses_Type = Counter32
_CGgsnSAQsSentPathResponses_Object = MibScalar
cGgsnSAQsSentPathResponses = _CGgsnSAQsSentPathResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 8),
    _CGgsnSAQsSentPathResponses_Type()
)
cGgsnSAQsSentPathResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsSentPathResponses.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsSentPathResponses.setDescription("This object indicates the number of path responses sent by the QS. The QS sends the node alive response to the CSG for node alive request and it sends the response for the echo request made by CSG, with valid restart counter.")
_CGgsnSAQsRcvdNegativeResponses_Type = Counter32
_CGgsnSAQsRcvdNegativeResponses_Object = MibScalar
cGgsnSAQsRcvdNegativeResponses = _CGgsnSAQsRcvdNegativeResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 9),
    _CGgsnSAQsRcvdNegativeResponses_Type()
)
cGgsnSAQsRcvdNegativeResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsRcvdNegativeResponses.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsRcvdNegativeResponses.setDescription("This object indicates the number of negative responses received from the CSG. The CSG sends negative GTP' acknowledgement and also the failure cause code in the quota push response.")
_CGgsnSAQsRequestsUnreplied_Type = Counter32
_CGgsnSAQsRequestsUnreplied_Object = MibScalar
cGgsnSAQsRequestsUnreplied = _CGgsnSAQsRequestsUnreplied_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 10),
    _CGgsnSAQsRequestsUnreplied_Type()
)
cGgsnSAQsRequestsUnreplied.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsRequestsUnreplied.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsRequestsUnreplied.setDescription("This object indicates the number of pending requests which are waiting for the response from CSG.")
_CGgsnSAQsSeqnumFailures_Type = Counter32
_CGgsnSAQsSeqnumFailures_Object = MibScalar
cGgsnSAQsSeqnumFailures = _CGgsnSAQsSeqnumFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 11),
    _CGgsnSAQsSeqnumFailures_Type()
)
cGgsnSAQsSeqnumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsSeqnumFailures.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsSeqnumFailures.setDescription("This object indicates the number of messages received without proper sequence number. The QS uses different pool of sequence numbers for quota management and path management messages. To manage these sequence numbers, QS utilizes the service of sequence number manager. For quota management messages the sequence numbers start from 1 and increases till 65535 and then wraps around.")
_CGgsnSAQsDroppedMsgs_Type = Counter32
_CGgsnSAQsDroppedMsgs_Object = MibScalar
cGgsnSAQsDroppedMsgs = _CGgsnSAQsDroppedMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 12),
    _CGgsnSAQsDroppedMsgs_Type()
)
cGgsnSAQsDroppedMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsDroppedMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsDroppedMsgs.setDescription("This object indicates the number of dropped messages. The QS verifies the GTP' header content before queuing an inbound message to the QS process. If any field is bad, it will drop the message before queuing.")
_CGgsnSAQsUnknownMsgs_Type = Counter32
_CGgsnSAQsUnknownMsgs_Object = MibScalar
cGgsnSAQsUnknownMsgs = _CGgsnSAQsUnknownMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 13),
    _CGgsnSAQsUnknownMsgs_Type()
)
cGgsnSAQsUnknownMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsUnknownMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsUnknownMsgs.setDescription("This object indicates the number of unknown messages in the QS.")
_CGgsnSAQsUnknownResponses_Type = Counter32
_CGgsnSAQsUnknownResponses_Object = MibScalar
cGgsnSAQsUnknownResponses = _CGgsnSAQsUnknownResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 14),
    _CGgsnSAQsUnknownResponses_Type()
)
cGgsnSAQsUnknownResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsUnknownResponses.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsUnknownResponses.setDescription("This object indicates the number of unknown responses received by the QS.")
_CGgsnSAQsIEErrorMsgs_Type = Counter32
_CGgsnSAQsIEErrorMsgs_Object = MibScalar
cGgsnSAQsIEErrorMsgs = _CGgsnSAQsIEErrorMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 15),
    _CGgsnSAQsIEErrorMsgs_Type()
)
cGgsnSAQsIEErrorMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsIEErrorMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsIEErrorMsgs.setDescription("This object indicates the number of messages received with IE error.")
_CGgsnSAQsBadSrcAddressMsgs_Type = Counter32
_CGgsnSAQsBadSrcAddressMsgs_Object = MibScalar
cGgsnSAQsBadSrcAddressMsgs = _CGgsnSAQsBadSrcAddressMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 16),
    _CGgsnSAQsBadSrcAddressMsgs_Type()
)
cGgsnSAQsBadSrcAddressMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsBadSrcAddressMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsBadSrcAddressMsgs.setDescription("This object indicates the number of messages with bad source address.")
_CGgsnSAQsVersionUnSupportedMsgs_Type = Counter32
_CGgsnSAQsVersionUnSupportedMsgs_Object = MibScalar
cGgsnSAQsVersionUnSupportedMsgs = _CGgsnSAQsVersionUnSupportedMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 17),
    _CGgsnSAQsVersionUnSupportedMsgs_Type()
)
cGgsnSAQsVersionUnSupportedMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsVersionUnSupportedMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsVersionUnSupportedMsgs.setDescription("This object indicates the number of messages with a higher version. The QS and CSG uses version '0' of GTP' for communication between them. If CSG sends message with higher version, QS will respond with the message 'version not supported'.")
_CGgsnSAQsMandTlvMissingMsgs_Type = Counter32
_CGgsnSAQsMandTlvMissingMsgs_Object = MibScalar
cGgsnSAQsMandTlvMissingMsgs = _CGgsnSAQsMandTlvMissingMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 18),
    _CGgsnSAQsMandTlvMissingMsgs_Type()
)
cGgsnSAQsMandTlvMissingMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsMandTlvMissingMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsMandTlvMissingMsgs.setDescription("This object indicates the number of messages sent by CSG with mandatory TLV missing. The message will be dropped.")
_CGgsnSAQsMandTlvIncorrectMsgs_Type = Counter32
_CGgsnSAQsMandTlvIncorrectMsgs_Object = MibScalar
cGgsnSAQsMandTlvIncorrectMsgs = _CGgsnSAQsMandTlvIncorrectMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 19),
    _CGgsnSAQsMandTlvIncorrectMsgs_Type()
)
cGgsnSAQsMandTlvIncorrectMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsMandTlvIncorrectMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsMandTlvIncorrectMsgs.setDescription("This object indicates the number of messages sent by the CSG with incorrect mandatory TLV.")
_CGgsnSAQsInvalidMsgFormats_Type = Counter32
_CGgsnSAQsInvalidMsgFormats_Object = MibScalar
cGgsnSAQsInvalidMsgFormats = _CGgsnSAQsInvalidMsgFormats_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 20),
    _CGgsnSAQsInvalidMsgFormats_Type()
)
cGgsnSAQsInvalidMsgFormats.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsInvalidMsgFormats.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsInvalidMsgFormats.setDescription("This object indicates the number of messages sent by the CSG with TLV of unexpected length. The QS will drop the message.")
_CGgsnSAQsNoResponseToMsgs_Type = Counter32
_CGgsnSAQsNoResponseToMsgs_Object = MibScalar
cGgsnSAQsNoResponseToMsgs = _CGgsnSAQsNoResponseToMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 2, 21),
    _CGgsnSAQsNoResponseToMsgs_Type()
)
cGgsnSAQsNoResponseToMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAQsNoResponseToMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQsNoResponseToMsgs.setDescription("This object indicates the number of messages sent from QS, for which there is no response from the CSG after n3/t3 retransmission.")
_CGgsnSAServiceAwareStatistics_ObjectIdentity = ObjectIdentity
cGgsnSAServiceAwareStatistics = _CGgsnSAServiceAwareStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3)
)
_CGgsnSANumServiceAwareApns_Type = Counter32
_CGgsnSANumServiceAwareApns_Object = MibScalar
cGgsnSANumServiceAwareApns = _CGgsnSANumServiceAwareApns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 1),
    _CGgsnSANumServiceAwareApns_Type()
)
cGgsnSANumServiceAwareApns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSANumServiceAwareApns.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSANumServiceAwareApns.setDescription("This object indicates the total number of service aware APNs.")
_CGgsnSATotalGgsnEvents_Type = Counter32
_CGgsnSATotalGgsnEvents_Object = MibScalar
cGgsnSATotalGgsnEvents = _CGgsnSATotalGgsnEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 2),
    _CGgsnSATotalGgsnEvents_Type()
)
cGgsnSATotalGgsnEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalGgsnEvents.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalGgsnEvents.setDescription("This object indicates the total number of GGSN events.")
_CGgsnSATotalCsgEvents_Type = Counter32
_CGgsnSATotalCsgEvents_Object = MibScalar
cGgsnSATotalCsgEvents = _CGgsnSATotalCsgEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 3),
    _CGgsnSATotalCsgEvents_Type()
)
cGgsnSATotalCsgEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalCsgEvents.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalCsgEvents.setDescription("This object indicates the total number of CSG events.")
_CGgsnSATotalDccaEvents_Type = Counter32
_CGgsnSATotalDccaEvents_Object = MibScalar
cGgsnSATotalDccaEvents = _CGgsnSATotalDccaEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 4),
    _CGgsnSATotalDccaEvents_Type()
)
cGgsnSATotalDccaEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalDccaEvents.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalDccaEvents.setDescription("This object indicates the total number of DCCA events.")
_CGgsnSATotalCreatedCategories_Type = Counter32
_CGgsnSATotalCreatedCategories_Object = MibScalar
cGgsnSATotalCreatedCategories = _CGgsnSATotalCreatedCategories_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 5),
    _CGgsnSATotalCreatedCategories_Type()
)
cGgsnSATotalCreatedCategories.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalCreatedCategories.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalCreatedCategories.setDescription("This object indicates the total number of categories that are created. Categories will not be statically configured in GGSN. GGSN learn about the categories for particular PDP session dynamically by DCCA server and CSG.")
_CGgsnSATotalCreatedSyncObjs_Type = Counter32
_CGgsnSATotalCreatedSyncObjs_Object = MibScalar
cGgsnSATotalCreatedSyncObjs = _CGgsnSATotalCreatedSyncObjs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 6),
    _CGgsnSATotalCreatedSyncObjs_Type()
)
cGgsnSATotalCreatedSyncObjs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalCreatedSyncObjs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalCreatedSyncObjs.setDescription("This object indicates the total number of synchronization objects that get created for each of the trigger, which keep track of the affected categories and their current state. The synchronization object contains: -Type of object -List of affected categories.")
_CGgsnSACategoryFsmRtnErrors_Type = Counter32
_CGgsnSACategoryFsmRtnErrors_Object = MibScalar
cGgsnSACategoryFsmRtnErrors = _CGgsnSACategoryFsmRtnErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 7),
    _CGgsnSACategoryFsmRtnErrors_Type()
)
cGgsnSACategoryFsmRtnErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACategoryFsmRtnErrors.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACategoryFsmRtnErrors.setDescription("This object indicates the number of errors, returned by category FSM.")
_CGgsnSATotalServiceAuthMsgs_Type = Counter32
_CGgsnSATotalServiceAuthMsgs_Object = MibScalar
cGgsnSATotalServiceAuthMsgs = _CGgsnSATotalServiceAuthMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 8),
    _CGgsnSATotalServiceAuthMsgs_Type()
)
cGgsnSATotalServiceAuthMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalServiceAuthMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalServiceAuthMsgs.setDescription("This object indicates the total number of service authorization messages sent by CSG.")
_CGgsnSATotalServiceStopMsgs_Type = Counter32
_CGgsnSATotalServiceStopMsgs_Object = MibScalar
cGgsnSATotalServiceStopMsgs = _CGgsnSATotalServiceStopMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 9),
    _CGgsnSATotalServiceStopMsgs_Type()
)
cGgsnSATotalServiceStopMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalServiceStopMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalServiceStopMsgs.setDescription("This object indicates total number of service stop messages received.")
_CGgsnSATotalQuotaGranted_Type = Counter32
_CGgsnSATotalQuotaGranted_Object = MibScalar
cGgsnSATotalQuotaGranted = _CGgsnSATotalQuotaGranted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 10),
    _CGgsnSATotalQuotaGranted_Type()
)
cGgsnSATotalQuotaGranted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalQuotaGranted.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalQuotaGranted.setDescription("This object indicates the total amount of quota granted.")
_CGgsnSATotalBlackListCategories_Type = Counter32
_CGgsnSATotalBlackListCategories_Object = MibScalar
cGgsnSATotalBlackListCategories = _CGgsnSATotalBlackListCategories_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 11),
    _CGgsnSATotalBlackListCategories_Type()
)
cGgsnSATotalBlackListCategories.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalBlackListCategories.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalBlackListCategories.setDescription("This object indicates the total number of categories which are blacklisted.")
_CGgsnSATotalRAREvents_Type = Counter32
_CGgsnSATotalRAREvents_Object = MibScalar
cGgsnSATotalRAREvents = _CGgsnSATotalRAREvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 12),
    _CGgsnSATotalRAREvents_Type()
)
cGgsnSATotalRAREvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalRAREvents.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalRAREvents.setDescription("This object indicates the total number of re-authorization (RAR) events.")
_CGgsnSATotalDeletePdps_Type = Counter32
_CGgsnSATotalDeletePdps_Object = MibScalar
cGgsnSATotalDeletePdps = _CGgsnSATotalDeletePdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 13),
    _CGgsnSATotalDeletePdps_Type()
)
cGgsnSATotalDeletePdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalDeletePdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalDeletePdps.setDescription("This object indicates the number PDPs which are deleted.")
_CGgsnSAFinalConvertToPostpaidPdps_Type = Counter32
_CGgsnSAFinalConvertToPostpaidPdps_Object = MibScalar
cGgsnSAFinalConvertToPostpaidPdps = _CGgsnSAFinalConvertToPostpaidPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 14),
    _CGgsnSAFinalConvertToPostpaidPdps_Type()
)
cGgsnSAFinalConvertToPostpaidPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSAFinalConvertToPostpaidPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAFinalConvertToPostpaidPdps.setDescription("This object indicates the number of prepaid PDPs which are converted to postpaid after reporting the final usage of the quota. The steps involved are: send quota return request to the CSG and if there is a synchronization object for Gn side trigger, send the update response and delete the sync object. Create a new sync object for this event. Make the category part of sync object.")
_CGgsnSATotalGgsnFailures_Type = Counter32
_CGgsnSATotalGgsnFailures_Object = MibScalar
cGgsnSATotalGgsnFailures = _CGgsnSATotalGgsnFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 15),
    _CGgsnSATotalGgsnFailures_Type()
)
cGgsnSATotalGgsnFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalGgsnFailures.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalGgsnFailures.setDescription("This object indicates the total number of GGSN failures (i.e., when GGSN fails to communicate with CSG or fail to receive response from DCCA server).")
_CGgsnSATotalCsgFailures_Type = Counter32
_CGgsnSATotalCsgFailures_Object = MibScalar
cGgsnSATotalCsgFailures = _CGgsnSATotalCsgFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 16),
    _CGgsnSATotalCsgFailures_Type()
)
cGgsnSATotalCsgFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalCsgFailures.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalCsgFailures.setDescription("This object indicates the total number of CSG failures (i.e., failure in communication with QS).")
_CGgsnSATotalDccaFailures_Type = Counter32
_CGgsnSATotalDccaFailures_Object = MibScalar
cGgsnSATotalDccaFailures = _CGgsnSATotalDccaFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 17),
    _CGgsnSATotalDccaFailures_Type()
)
cGgsnSATotalDccaFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalDccaFailures.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalDccaFailures.setDescription("This object indicates the number of failures, in DCCA server.")
_CGgsnSATotalDeletedCategories_Type = Counter32
_CGgsnSATotalDeletedCategories_Object = MibScalar
cGgsnSATotalDeletedCategories = _CGgsnSATotalDeletedCategories_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 18),
    _CGgsnSATotalDeletedCategories_Type()
)
cGgsnSATotalDeletedCategories.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalDeletedCategories.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalDeletedCategories.setDescription("This object indicates the total number of categories, which are deleted from the list.")
_CGgsnSATotalDeletedSyncObjects_Type = Counter32
_CGgsnSATotalDeletedSyncObjects_Object = MibScalar
cGgsnSATotalDeletedSyncObjects = _CGgsnSATotalDeletedSyncObjects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 19),
    _CGgsnSATotalDeletedSyncObjects_Type()
)
cGgsnSATotalDeletedSyncObjects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalDeletedSyncObjects.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalDeletedSyncObjects.setDescription("This object indicates the total number of synchronization objects which are deleted.")
_CGgsnSATotalQuotaPushAcks_Type = Counter32
_CGgsnSATotalQuotaPushAcks_Object = MibScalar
cGgsnSATotalQuotaPushAcks = _CGgsnSATotalQuotaPushAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 20),
    _CGgsnSATotalQuotaPushAcks_Type()
)
cGgsnSATotalQuotaPushAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalQuotaPushAcks.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalQuotaPushAcks.setDescription("This object indicates the total number of acknowledgements received for the quota push event.")
_CGgsnSATotalServiceReAuthMsgs_Type = Counter32
_CGgsnSATotalServiceReAuthMsgs_Object = MibScalar
cGgsnSATotalServiceReAuthMsgs = _CGgsnSATotalServiceReAuthMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 21),
    _CGgsnSATotalServiceReAuthMsgs_Type()
)
cGgsnSATotalServiceReAuthMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalServiceReAuthMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalServiceReAuthMsgs.setDescription("This object indicates the total number of service re-authorization messages sent by CSG.")
_CGgsnSATotalQuotaReturns_Type = Counter32
_CGgsnSATotalQuotaReturns_Object = MibScalar
cGgsnSATotalQuotaReturns = _CGgsnSATotalQuotaReturns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 22),
    _CGgsnSATotalQuotaReturns_Type()
)
cGgsnSATotalQuotaReturns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalQuotaReturns.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalQuotaReturns.setDescription("This object indicates the total number of quota return message sent by CSG.")
_CGgsnSATotalTerminateCategories_Type = Counter32
_CGgsnSATotalTerminateCategories_Object = MibScalar
cGgsnSATotalTerminateCategories = _CGgsnSATotalTerminateCategories_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 23),
    _CGgsnSATotalTerminateCategories_Type()
)
cGgsnSATotalTerminateCategories.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalTerminateCategories.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalTerminateCategories.setDescription("This object indicates the total number of categories which are terminated. The category is terminated, if: -PDP session is terminated -Category Termination event in CCA message -QHT expires for a category.")
_CGgsnSATotalUnknownCategories_Type = Counter32
_CGgsnSATotalUnknownCategories_Object = MibScalar
cGgsnSATotalUnknownCategories = _CGgsnSATotalUnknownCategories_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 24),
    _CGgsnSATotalUnknownCategories_Type()
)
cGgsnSATotalUnknownCategories.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalUnknownCategories.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalUnknownCategories.setDescription("This object indicates the total number of unknown categories.")
_CGgsnSATotalRatingChanges_Type = Counter32
_CGgsnSATotalRatingChanges_Object = MibScalar
cGgsnSATotalRatingChanges = _CGgsnSATotalRatingChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 25),
    _CGgsnSATotalRatingChanges_Type()
)
cGgsnSATotalRatingChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalRatingChanges.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalRatingChanges.setDescription("This object indicates the total number of rating condition change events. Rating condition change is typically an update request from SGSN involving SGSN change or QOS change.")
_CGgsnSATotalPostpaidConversions_Type = Counter32
_CGgsnSATotalPostpaidConversions_Object = MibScalar
cGgsnSATotalPostpaidConversions = _CGgsnSATotalPostpaidConversions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 26),
    _CGgsnSATotalPostpaidConversions_Type()
)
cGgsnSATotalPostpaidConversions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalPostpaidConversions.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalPostpaidConversions.setDescription("This object indicates the total number of conversions, from prepaid to postpaid.")
_CGgsnSATotalDummyQuotas_Type = Counter32
_CGgsnSATotalDummyQuotas_Object = MibScalar
cGgsnSATotalDummyQuotas = _CGgsnSATotalDummyQuotas_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 27),
    _CGgsnSATotalDummyQuotas_Type()
)
cGgsnSATotalDummyQuotas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalDummyQuotas.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalDummyQuotas.setDescription("This object indicates the total amount of dummy quota pushed to CSG.")
_CGgsnSATotalPrepaidUsers_Type = Counter32
_CGgsnSATotalPrepaidUsers_Object = MibScalar
cGgsnSATotalPrepaidUsers = _CGgsnSATotalPrepaidUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 28),
    _CGgsnSATotalPrepaidUsers_Type()
)
cGgsnSATotalPrepaidUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalPrepaidUsers.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalPrepaidUsers.setDescription("This object indicates the total number of prepaid users.")
_CGgsnSATotalPostpaidUsers_Type = Counter32
_CGgsnSATotalPostpaidUsers_Object = MibScalar
cGgsnSATotalPostpaidUsers = _CGgsnSATotalPostpaidUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 29),
    _CGgsnSATotalPostpaidUsers_Type()
)
cGgsnSATotalPostpaidUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSATotalPostpaidUsers.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSATotalPostpaidUsers.setDescription("This object indicates the total number of postpaid users.")
_CGgsnSARejDccaFailures_Type = Counter32
_CGgsnSARejDccaFailures_Object = MibScalar
cGgsnSARejDccaFailures = _CGgsnSARejDccaFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 30),
    _CGgsnSARejDccaFailures_Type()
)
cGgsnSARejDccaFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSARejDccaFailures.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSARejDccaFailures.setDescription("This object indicates the total number of PDP sessions, which are rejected due to DCCA failure.")
_CGgsnSARejCsgFailures_Type = Counter32
_CGgsnSARejCsgFailures_Object = MibScalar
cGgsnSARejCsgFailures = _CGgsnSARejCsgFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 1, 3, 31),
    _CGgsnSARejCsgFailures_Type()
)
cGgsnSARejCsgFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSARejCsgFailures.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSARejCsgFailures.setDescription("This object indicates the total number of rejected PDPs due to CSG failure.")
_CGgsnSANotifMgmt_ObjectIdentity = ObjectIdentity
cGgsnSANotifMgmt = _CGgsnSANotifMgmt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 2)
)


class _CGgsnSACsgNotifEnabled_Type(TruthValue):
    """Custom type cGgsnSACsgNotifEnabled based on TruthValue"""
    defaultValue = 2


_CGgsnSACsgNotifEnabled_Type.__name__ = "TruthValue"
_CGgsnSACsgNotifEnabled_Object = MibScalar
cGgsnSACsgNotifEnabled = _CGgsnSACsgNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 2, 1),
    _CGgsnSACsgNotifEnabled_Type()
)
cGgsnSACsgNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnSACsgNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgNotifEnabled.setDescription("Indicates whether cGgsnSACsgR100StateUpNotif notification and cGgsnSACsgR100StateDownNotif notification will be sent when the path state between CSG and QS goes UP/DOWN. - 'true', it will enable the device to send a notification. - 'false', it will prevent the device from sending out a notification.")


class _CGgsnSADccaNotifEnabled_Type(TruthValue):
    """Custom type cGgsnSADccaNotifEnabled based on TruthValue"""
    defaultValue = 2


_CGgsnSADccaNotifEnabled_Type.__name__ = "TruthValue"
_CGgsnSADccaNotifEnabled_Object = MibScalar
cGgsnSADccaNotifEnabled = _CGgsnSADccaNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 2, 2),
    _CGgsnSADccaNotifEnabled_Type()
)
cGgsnSADccaNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnSADccaNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaNotifEnabled.setDescription("Indicates whether cGgsnSADccaEndUsrServDeniedNotif, cGgsnSADccaCreditLimReachedNotif, cGgsnSADccaUserUnknownNotif, cGgsnSADccaRatingFailed, cGgsnSADccaAuthRejectedNotif notifications will be sent when a notification is generated by the device. - 'true', it will enable the device to send a notification. - 'false', it will prevent the device from sending out a notification.")
_CGgsnSAConfigurations_ObjectIdentity = ObjectIdentity
cGgsnSAConfigurations = _CGgsnSAConfigurations_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3)
)


class _CGgsnSAServiceAware_Type(TruthValue):
    """Custom type cGgsnSAServiceAware based on TruthValue"""
    defaultValue = 2


_CGgsnSAServiceAware_Type.__name__ = "TruthValue"
_CGgsnSAServiceAware_Object = MibScalar
cGgsnSAServiceAware = _CGgsnSAServiceAware_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 1),
    _CGgsnSAServiceAware_Type()
)
cGgsnSAServiceAware.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnSAServiceAware.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAServiceAware.setDescription("This object specifies the service-aware feature on GGSN. If this object is set to 'true', all service-aware features (e.g. quota-server, csg, dcca) can be seen. If this object is set to 'false', it will disable the GGSN service from the GPRS service.")
_CGgsnSADccaProfileTable_Object = MibTable
cGgsnSADccaProfileTable = _CGgsnSADccaProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cGgsnSADccaProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaProfileTable.setDescription("The table represents a list of DCCA profiles. The GPRS-DCCA-Client component is responsible for interfacing with the DCCA server. A DCCA profile defines the DCCA server group. The DCCA client specific configurations will be put in a DCCA profile table, and it is indexed by profile name. The agent can create/destroy/modify a profile as a result of actions from the local console. The table objects can be modified, when the RowStatus (cGgsnSADccaRowStatus) is active.")
_CGgsnSADccaProfileEntry_Object = MibTableRow
cGgsnSADccaProfileEntry = _CGgsnSADccaProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1)
)
cGgsnSADccaProfileEntry.setIndexNames(
    (0, "CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaProfileName"),
)
if mibBuilder.loadTexts:
    cGgsnSADccaProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaProfileEntry.setDescription("An entry contains DCCA profile, which interact with DCCA server for quota negotiation and usage reporting. The entries in this table are stored in NVRAM when the agent writes the configuration to memory before restart.")
_CGgsnSADccaProfileName_Type = SnmpAdminString
_CGgsnSADccaProfileName_Object = MibTableColumn
cGgsnSADccaProfileName = _CGgsnSADccaProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1, 1),
    _CGgsnSADccaProfileName_Type()
)
cGgsnSADccaProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnSADccaProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaProfileName.setDescription("This object specifies the DCCA profile name. The GGSN contacts the DCCA server, for online billing, if the DCCA profile name is set in charging profile.")
_CGgsnSADccaAuthorization_Type = SnmpAdminString
_CGgsnSADccaAuthorization_Object = MibTableColumn
cGgsnSADccaAuthorization = _CGgsnSADccaAuthorization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1, 2),
    _CGgsnSADccaAuthorization_Type()
)
cGgsnSADccaAuthorization.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSADccaAuthorization.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaAuthorization.setDescription("This object must be set to a valid value upon transition of the entry to the 'active' state. The object defines the authorization method list (given by AAA authorization) referencing the DIAMETER server group, which are defined in an AAA server group.")


class _CGgsnSADccaCcfh_Type(Integer32):
    """Custom type cGgsnSADccaCcfh based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("terminate", 1),
          ("retryTerminate", 2),
          ("continue", 3))
    )


_CGgsnSADccaCcfh_Type.__name__ = "Integer32"
_CGgsnSADccaCcfh_Object = MibTableColumn
cGgsnSADccaCcfh = _CGgsnSADccaCcfh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1, 3),
    _CGgsnSADccaCcfh_Type()
)
cGgsnSADccaCcfh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSADccaCcfh.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaCcfh.setDescription("This object specifies the CCFH attribute. The CCFH value governs the behavior of credit control client in fault situations. When the response is not received from the DCCA server within the configured retransmit timer, handling is done based on the CCFH attribute for the session. - 'continue': The CCFH will allow the PDP context to continue and allow the traffic. - 'terminate': It will terminate the PDP context and the CC session. - 'retryTerminate': The DCCA client retries an alternate server and if 'fail-to send' condition occur, then PDP context will be terminated.")
_CGgsnSADccaDestinationRealm_Type = SnmpAdminString
_CGgsnSADccaDestinationRealm_Object = MibTableColumn
cGgsnSADccaDestinationRealm = _CGgsnSADccaDestinationRealm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1, 4),
    _CGgsnSADccaDestinationRealm_Type()
)
cGgsnSADccaDestinationRealm.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSADccaDestinationRealm.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaDestinationRealm.setDescription("Destination realm is to be sent within the CCR (Initial) request. This is the mandatory configuration while defining the row and can be changed when the row is still active. For subsequent CCRs, the original-realm AVP received in the last CCA is used as destination-realm.")


class _CGgsnSADccaSessionFailover_Type(TruthValue):
    """Custom type cGgsnSADccaSessionFailover based on TruthValue"""
    defaultValue = 2


_CGgsnSADccaSessionFailover_Type.__name__ = "TruthValue"
_CGgsnSADccaSessionFailover_Object = MibTableColumn
cGgsnSADccaSessionFailover = _CGgsnSADccaSessionFailover_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1, 5),
    _CGgsnSADccaSessionFailover_Type()
)
cGgsnSADccaSessionFailover.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSADccaSessionFailover.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaSessionFailover.setDescription("This object specifies whether session failover is supported or not. If this object is set to 'false', credit control session will never be moved to an alternate server. If this object is set to 'true', DCCA client will move the session to an alternate server.")


class _CGgsnSADccaTxTimeout_Type(Unsigned32):
    """Custom type cGgsnSADccaTxTimeout based on Unsigned32"""
    defaultValue = 10


_CGgsnSADccaTxTimeout_Type.__name__ = "Unsigned32"
_CGgsnSADccaTxTimeout_Object = MibTableColumn
cGgsnSADccaTxTimeout = _CGgsnSADccaTxTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1, 6),
    _CGgsnSADccaTxTimeout_Type()
)
cGgsnSADccaTxTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSADccaTxTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaTxTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cGgsnSADccaTxTimeout.setDescription("This object specifies the retransmit timer value for DCCA client. The retransmit timeout is to be used for CCR messages. The DCCA specification defines a retransmit timer (Tx) that is used by the client to supervise the communication with the server, because for pre-paid services, the end user expects the response from the network in a reasonable time, thus the DCCA client shall react faster than the underlying base protocol. When the retransmit timer elapses, the DCCA client will take an action on the PDP context depending on the current value of CCFH for that session. The retransmit timer is started with each CCR (initial) and CCR (update). Since multiple CCR (update) messages are possible, if one CCR (update) message is pending, a subsequent CCR (update) message restart the timer. When answer to all pending CCR (update) messages are received, the retransmit timer is stopped.")


class _CGgsnSADccaTriggerSgsnChange_Type(TruthValue):
    """Custom type cGgsnSADccaTriggerSgsnChange based on TruthValue"""
    defaultValue = 2


_CGgsnSADccaTriggerSgsnChange_Type.__name__ = "TruthValue"
_CGgsnSADccaTriggerSgsnChange_Object = MibTableColumn
cGgsnSADccaTriggerSgsnChange = _CGgsnSADccaTriggerSgsnChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1, 7),
    _CGgsnSADccaTriggerSgsnChange_Type()
)
cGgsnSADccaTriggerSgsnChange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSADccaTriggerSgsnChange.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaTriggerSgsnChange.setDescription("This object takes effect only for generic DCCA implementation. For customer specific implementation it does not have any effect. - 'true': Then change in the SGSN is considered as trigger for quota re-authorization. - 'false': Change in SGSN will not cause quota re-authorization. Modifying this object will not take any effect on existing PDPs using this DCCA profile. Only new PDP contexts using the DCCA profile will be based on the new change.")


class _CGgsnSADccaTriggerQosChange_Type(TruthValue):
    """Custom type cGgsnSADccaTriggerQosChange based on TruthValue"""
    defaultValue = 2


_CGgsnSADccaTriggerQosChange_Type.__name__ = "TruthValue"
_CGgsnSADccaTriggerQosChange_Object = MibTableColumn
cGgsnSADccaTriggerQosChange = _CGgsnSADccaTriggerQosChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1, 8),
    _CGgsnSADccaTriggerQosChange_Type()
)
cGgsnSADccaTriggerQosChange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSADccaTriggerQosChange.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaTriggerQosChange.setDescription("This object takes effect only for generic DCCA implementation. For customer specific implementation it does not have any effect. - 'true': QOS change is considered as trigger for quota re-authorization. - 'false': quota re-authorization will not take place when when there is change in QOS. Change in the trigger effect new PDP contexts.")
_CGgsnSADccaRowStatus_Type = RowStatus
_CGgsnSADccaRowStatus_Object = MibTableColumn
cGgsnSADccaRowStatus = _CGgsnSADccaRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1, 9),
    _CGgsnSADccaRowStatus_Type()
)
cGgsnSADccaRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSADccaRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table.")


class _CGgsnSADccaTriggerPlmnChange_Type(TruthValue):
    """Custom type cGgsnSADccaTriggerPlmnChange based on TruthValue"""
    defaultValue = 2


_CGgsnSADccaTriggerPlmnChange_Type.__name__ = "TruthValue"
_CGgsnSADccaTriggerPlmnChange_Object = MibTableColumn
cGgsnSADccaTriggerPlmnChange = _CGgsnSADccaTriggerPlmnChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1, 10),
    _CGgsnSADccaTriggerPlmnChange_Type()
)
cGgsnSADccaTriggerPlmnChange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSADccaTriggerPlmnChange.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaTriggerPlmnChange.setDescription("The value of this object takes effect only when DCCA client is configured as standard specfic. - 'true': PLMN ID change is considered as trigger for quota re-authorization. - 'false': PLMN ID change is not considered as trigger for quota re-authorization. This trigger will have effect on new PDPs, which are created after enabling the trigger.")


class _CGgsnSADccaTriggerRatChange_Type(TruthValue):
    """Custom type cGgsnSADccaTriggerRatChange based on TruthValue"""
    defaultValue = 2


_CGgsnSADccaTriggerRatChange_Type.__name__ = "TruthValue"
_CGgsnSADccaTriggerRatChange_Object = MibTableColumn
cGgsnSADccaTriggerRatChange = _CGgsnSADccaTriggerRatChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1, 11),
    _CGgsnSADccaTriggerRatChange_Type()
)
cGgsnSADccaTriggerRatChange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSADccaTriggerRatChange.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaTriggerRatChange.setDescription("The value of this object takes effect only when DCCA client is configured as standard specfic. - 'true': RAT change is considered as trigger for quota re-authorization. - 'false': RAT change is not considered as trigger for quota re-authorization. This trigger will have effect on new PDPs, which are created after enabling the trigger.")


class _CGgsnSADccaTriggerUserLocChange_Type(TruthValue):
    """Custom type cGgsnSADccaTriggerUserLocChange based on TruthValue"""
    defaultValue = 2


_CGgsnSADccaTriggerUserLocChange_Type.__name__ = "TruthValue"
_CGgsnSADccaTriggerUserLocChange_Object = MibTableColumn
cGgsnSADccaTriggerUserLocChange = _CGgsnSADccaTriggerUserLocChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 2, 1, 12),
    _CGgsnSADccaTriggerUserLocChange_Type()
)
cGgsnSADccaTriggerUserLocChange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSADccaTriggerUserLocChange.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaTriggerUserLocChange.setDescription("The value of this object takes effect only when the object cGgsnSADcccClci is set to the value 'a3Gpp(1)' which indicates that the DCCA client is configured as standard specific. The value of the object cGgsnSADccaTriggerUserLocChange indicates whether a change in the geographical location of the MS is considered as a trigger for quota re-authorization. - 'true': User location change is considered as trigger for quota re-authorization. - 'false': User location change is not considered as trigger for quota re-authorization. This trigger will have effect on new PDPs, which are created after enabling the trigger.")


class _CGgsnSADccaClci_Type(Integer32):
    """Custom type cGgsnSADccaClci based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("a3Gpp", 1),
          ("clci", 2))
    )


_CGgsnSADccaClci_Type.__name__ = "Integer32"
_CGgsnSADccaClci_Object = MibScalar
cGgsnSADccaClci = _CGgsnSADccaClci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 3),
    _CGgsnSADccaClci_Type()
)
cGgsnSADccaClci.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnSADccaClci.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSADccaClci.setDescription("This object is introduced to make GGSN's DCCA implementation a customer specific. The objective of this configuration is for GPRS client to add some vodafone specific attributes to the request message. - 'none': DCCA implementation not specified. - 'clci': DCCA implementation is customer specific. - 'a3Gpp': DCCA implementation is standard specific.")
_CGgsnSACsgTable_Object = MibTable
cGgsnSACsgTable = _CGgsnSACsgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cGgsnSACsgTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgTable.setDescription("The table contains the list of CSG groups indexed by the CSG group name. A pair of CSG instances works with the QS together, to achieve CSG redundancy. But only one of them is active, performing the packet forwarding functionality at any time. User information is replicated from the active to the standby. The pair appears as one virtual CSG to the rest of the network by using a virtual IP address on both of them. This virtual address is the address to be used for the CSG.")
_CGgsnSACsgEntry_Object = MibTableRow
cGgsnSACsgEntry = _CGgsnSACsgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4, 1)
)
cGgsnSACsgEntry.setIndexNames(
    (0, "CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgGroupName"),
)
if mibBuilder.loadTexts:
    cGgsnSACsgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgEntry.setDescription("An entry represents the CSG group and the virtual address to reach the CSG.")
_CGgsnSACsgGroupName_Type = SnmpAdminString
_CGgsnSACsgGroupName_Object = MibTableColumn
cGgsnSACsgGroupName = _CGgsnSACsgGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4, 1, 1),
    _CGgsnSACsgGroupName_Type()
)
cGgsnSACsgGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnSACsgGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgGroupName.setDescription("This object identifies the CSG group. The name of CSG group is used by the QS to establish the path between CSG-QS.")


class _CGgsnSACsgRealAddressType_Type(InetAddressType):
    """Custom type cGgsnSACsgRealAddressType based on InetAddressType"""
    defaultValue = 1


_CGgsnSACsgRealAddressType_Type.__name__ = "InetAddressType"
_CGgsnSACsgRealAddressType_Object = MibTableColumn
cGgsnSACsgRealAddressType = _CGgsnSACsgRealAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4, 1, 2),
    _CGgsnSACsgRealAddressType_Type()
)
cGgsnSACsgRealAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSACsgRealAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgRealAddressType.setDescription("This object specifies the type of Internet address specified by cGgsnSACsgRealAddress1 and cGgsnSACsgRealAddress2.")
_CGgsnSACsgRealAddress1_Type = InetAddress
_CGgsnSACsgRealAddress1_Object = MibTableColumn
cGgsnSACsgRealAddress1 = _CGgsnSACsgRealAddress1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4, 1, 3),
    _CGgsnSACsgRealAddress1_Type()
)
cGgsnSACsgRealAddress1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSACsgRealAddress1.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgRealAddress1.setDescription("This object specifies the address of real CSG. The addrress associated with each CSG is called real address and the address associated with the CSG group is called virtual address. This is not an essential configuration for CSG and QS inter-working. But it will serve as an additional security check against the source of messages.")
_CGgsnSACsgRealAddress2_Type = InetAddress
_CGgsnSACsgRealAddress2_Object = MibTableColumn
cGgsnSACsgRealAddress2 = _CGgsnSACsgRealAddress2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4, 1, 4),
    _CGgsnSACsgRealAddress2_Type()
)
cGgsnSACsgRealAddress2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSACsgRealAddress2.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgRealAddress2.setDescription("This object configures the real address of the second real CSG. The type of the address for two real CSGs are specified by cGgsnSACsgRealAddressType.")


class _CGgsnSACsgVirtualAddressType_Type(InetAddressType):
    """Custom type cGgsnSACsgVirtualAddressType based on InetAddressType"""
    defaultValue = 1


_CGgsnSACsgVirtualAddressType_Type.__name__ = "InetAddressType"
_CGgsnSACsgVirtualAddressType_Object = MibTableColumn
cGgsnSACsgVirtualAddressType = _CGgsnSACsgVirtualAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4, 1, 5),
    _CGgsnSACsgVirtualAddressType_Type()
)
cGgsnSACsgVirtualAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSACsgVirtualAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgVirtualAddressType.setDescription("This object specifies the type of Internet address specified by cGgsnSACsgVirtualAddress.")
_CGgsnSACsgVirtualAddress_Type = InetAddress
_CGgsnSACsgVirtualAddress_Object = MibTableColumn
cGgsnSACsgVirtualAddress = _CGgsnSACsgVirtualAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4, 1, 6),
    _CGgsnSACsgVirtualAddress_Type()
)
cGgsnSACsgVirtualAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSACsgVirtualAddress.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgVirtualAddress.setDescription("This object specifies the virtual address of the CSG group. QS will send all its requests to this address. The path between QS and CSG will come up after configuring this address. Hence it is very important configuration object for proper QS and CSG inter-working. The type of the address is specified by the object cGgsnSAVirtualAddressType.")


class _CGgsnSACsgPort_Type(InetPortNumber):
    """Custom type cGgsnSACsgPort based on InetPortNumber"""
    defaultValue = 3386


_CGgsnSACsgPort_Type.__name__ = "InetPortNumber"
_CGgsnSACsgPort_Object = MibTableColumn
cGgsnSACsgPort = _CGgsnSACsgPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4, 1, 7),
    _CGgsnSACsgPort_Type()
)
cGgsnSACsgPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSACsgPort.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgPort.setDescription("This object is used to configure the port to which the CSG listens for QS traffic.")
_CGgsnSACsgRowStatus_Type = RowStatus
_CGgsnSACsgRowStatus_Object = MibTableColumn
cGgsnSACsgRowStatus = _CGgsnSACsgRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4, 1, 8),
    _CGgsnSACsgRowStatus_Type()
)
cGgsnSACsgRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSACsgRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgRowStatus.setDescription("This object is used to create new row into the table or deletes the existing one.")


class _CGgsnSACsgAaaAcctGroup_Type(SnmpAdminString):
    """Custom type cGgsnSACsgAaaAcctGroup based on SnmpAdminString"""
    defaultValue = OctetString("")


_CGgsnSACsgAaaAcctGroup_Type.__name__ = "SnmpAdminString"
_CGgsnSACsgAaaAcctGroup_Object = MibTableColumn
cGgsnSACsgAaaAcctGroup = _CGgsnSACsgAaaAcctGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4, 1, 9),
    _CGgsnSACsgAaaAcctGroup_Type()
)
cGgsnSACsgAaaAcctGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSACsgAaaAcctGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgAaaAcctGroup.setDescription("This object specifies the name of the AAA server group used for accounting. If there is no AAA accounting server group present then the value of this object will be an empty string. This object can be modified when the value of cGgsnSACsgRowStatus object is 'active'.")
_CGgsnSACsgPathState_Type = CGgsnCsgPathState
_CGgsnSACsgPathState_Object = MibTableColumn
cGgsnSACsgPathState = _CGgsnSACsgPathState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4, 1, 10),
    _CGgsnSACsgPathState_Type()
)
cGgsnSACsgPathState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgPathState.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgPathState.setDescription("This object indicates the CSG path state.")
_CGgsnSACsgNumPdps_Type = Unsigned32
_CGgsnSACsgNumPdps_Object = MibTableColumn
cGgsnSACsgNumPdps = _CGgsnSACsgNumPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 4, 1, 11),
    _CGgsnSACsgNumPdps_Type()
)
cGgsnSACsgNumPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSACsgNumPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSACsgNumPdps.setDescription("This object indicates the number of PDPs created for the entry.")
_CGgsnSAQuotaServerTable_Object = MibTable
cGgsnSAQuotaServerTable = _CGgsnSAQuotaServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 5)
)
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerTable.setDescription("This table contains the list of quota servers indexed by QS name. GGSN acts as a QS. The responsibilities of QS are: - Handle the incoming path management messages from the CSG. - Handle the incoming quota management messages from the CSG, and feed events and usage reports to the DCCA category instance FSM. - Provide interface to other modules to send quota management messages (requests and responses)to the CSG. An entry is created when user configures the quota server name.")
_CGgsnSAQuotaServerEntry_Object = MibTableRow
cGgsnSAQuotaServerEntry = _CGgsnSAQuotaServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 5, 1)
)
cGgsnSAQuotaServerEntry.setIndexNames(
    (0, "CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQuotaServerName"),
)
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerEntry.setDescription("An entry represents the quota server name and interface details.")
_CGgsnSAQuotaServerName_Type = SnmpAdminString
_CGgsnSAQuotaServerName_Object = MibTableColumn
cGgsnSAQuotaServerName = _CGgsnSAQuotaServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 5, 1, 1),
    _CGgsnSAQuotaServerName_Type()
)
cGgsnSAQuotaServerName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerName.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerName.setDescription("This object is used to identify the QS.")
_CGgsnSAQuotaServerInterface_Type = SnmpAdminString
_CGgsnSAQuotaServerInterface_Object = MibTableColumn
cGgsnSAQuotaServerInterface = _CGgsnSAQuotaServerInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 5, 1, 2),
    _CGgsnSAQuotaServerInterface_Type()
)
cGgsnSAQuotaServerInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerInterface.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerInterface.setDescription("This object specifies the logical/virtual interface to be used by the QS with the interface name. The address on this interface become the QS's address. To communicate with the CSG, the QS use its own address which is different than the GGSN's own address on its virtual-template interface. This is very essential configuration for proper QS and CSG inter-working.")
_CGgsnSAQuotaServerCsgGroup_Type = SnmpAdminString
_CGgsnSAQuotaServerCsgGroup_Object = MibTableColumn
cGgsnSAQuotaServerCsgGroup = _CGgsnSAQuotaServerCsgGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 5, 1, 3),
    _CGgsnSAQuotaServerCsgGroup_Type()
)
cGgsnSAQuotaServerCsgGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerCsgGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerCsgGroup.setDescription("This object associates the QS configuration set to the CSG group, given by group-name. This object must be set for such association before both set of configurations can work together.")


class _CGgsnSAQuotaServerEchoInterval_Type(Integer32):
    """Custom type cGgsnSAQuotaServerEchoInterval based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(60, 65535),
    )


_CGgsnSAQuotaServerEchoInterval_Type.__name__ = "Integer32"
_CGgsnSAQuotaServerEchoInterval_Object = MibTableColumn
cGgsnSAQuotaServerEchoInterval = _CGgsnSAQuotaServerEchoInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 5, 1, 4),
    _CGgsnSAQuotaServerEchoInterval_Type()
)
cGgsnSAQuotaServerEchoInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerEchoInterval.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerEchoInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerEchoInterval.setDescription("This object specifies the echo interval for QS path management. When the value is set to zero(0),it will disable the GGSN-QS originated echoes.")


class _CGgsnSAQuotaServerN3Requests_Type(Integer32):
    """Custom type cGgsnSAQuotaServerN3Requests based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CGgsnSAQuotaServerN3Requests_Type.__name__ = "Integer32"
_CGgsnSAQuotaServerN3Requests_Object = MibTableColumn
cGgsnSAQuotaServerN3Requests = _CGgsnSAQuotaServerN3Requests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 5, 1, 5),
    _CGgsnSAQuotaServerN3Requests_Type()
)
cGgsnSAQuotaServerN3Requests.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerN3Requests.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerN3Requests.setDescription("This object configures the number of retries for message transmission to CSG.")


class _CGgsnSAQuotaServerT3Response_Type(Integer32):
    """Custom type cGgsnSAQuotaServerT3Response based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CGgsnSAQuotaServerT3Response_Type.__name__ = "Integer32"
_CGgsnSAQuotaServerT3Response_Object = MibTableColumn
cGgsnSAQuotaServerT3Response = _CGgsnSAQuotaServerT3Response_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 5, 1, 6),
    _CGgsnSAQuotaServerT3Response_Type()
)
cGgsnSAQuotaServerT3Response.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerT3Response.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerT3Response.setDescription("This object specifies the waiting time for a message in response from the CSG in seconds.")
_CGgsnSAQuotaServerRowStatus_Type = RowStatus
_CGgsnSAQuotaServerRowStatus_Object = MibTableColumn
cGgsnSAQuotaServerRowStatus = _CGgsnSAQuotaServerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 5, 1, 7),
    _CGgsnSAQuotaServerRowStatus_Type()
)
cGgsnSAQuotaServerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerRowStatus.setDescription("This object creates new row into the table or deletes the existing one.")


class _CGgsnSAQuotaServerSvcMsgEnabled_Type(TruthValue):
    """Custom type cGgsnSAQuotaServerSvcMsgEnabled based on TruthValue"""
    defaultValue = 2


_CGgsnSAQuotaServerSvcMsgEnabled_Type.__name__ = "TruthValue"
_CGgsnSAQuotaServerSvcMsgEnabled_Object = MibTableColumn
cGgsnSAQuotaServerSvcMsgEnabled = _CGgsnSAQuotaServerSvcMsgEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 3, 5, 1, 8),
    _CGgsnSAQuotaServerSvcMsgEnabled_Type()
)
cGgsnSAQuotaServerSvcMsgEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerSvcMsgEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAQuotaServerSvcMsgEnabled.setDescription("This object enables the quota server interface to be capable of exchange service control messages.")
_CGgsnSANotifInfo_ObjectIdentity = ObjectIdentity
cGgsnSANotifInfo = _CGgsnSANotifInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 4)
)
_CGgsnSANotifCsgRealAddressType_Type = InetAddressType
_CGgsnSANotifCsgRealAddressType_Object = MibScalar
cGgsnSANotifCsgRealAddressType = _CGgsnSANotifCsgRealAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 4, 1),
    _CGgsnSANotifCsgRealAddressType_Type()
)
cGgsnSANotifCsgRealAddressType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnSANotifCsgRealAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSANotifCsgRealAddressType.setDescription("This object indicates the type of IP address, for real address of the CSG group.")
_CGgsnSANotifCsgRealAddress_Type = InetAddress
_CGgsnSANotifCsgRealAddress_Object = MibScalar
cGgsnSANotifCsgRealAddress = _CGgsnSANotifCsgRealAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 4, 2),
    _CGgsnSANotifCsgRealAddress_Type()
)
cGgsnSANotifCsgRealAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnSANotifCsgRealAddress.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSANotifCsgRealAddress.setDescription("This object indicates the real IP address of the CSG group.")
_CGgsnSANotifCsgVirtualAddrType_Type = InetAddressType
_CGgsnSANotifCsgVirtualAddrType_Object = MibScalar
cGgsnSANotifCsgVirtualAddrType = _CGgsnSANotifCsgVirtualAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 4, 3),
    _CGgsnSANotifCsgVirtualAddrType_Type()
)
cGgsnSANotifCsgVirtualAddrType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnSANotifCsgVirtualAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSANotifCsgVirtualAddrType.setDescription("This object indicates the type of IP address, for virtual address of the CSG group.")
_CGgsnSANotifCsgVirtualAddress_Type = InetAddress
_CGgsnSANotifCsgVirtualAddress_Object = MibScalar
cGgsnSANotifCsgVirtualAddress = _CGgsnSANotifCsgVirtualAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 4, 4),
    _CGgsnSANotifCsgVirtualAddress_Type()
)
cGgsnSANotifCsgVirtualAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnSANotifCsgVirtualAddress.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSANotifCsgVirtualAddress.setDescription("This object indicates the virtual IP address of the CSG group.")


class _CGgsnSANotifCsgPort_Type(InetPortNumber):
    """Custom type cGgsnSANotifCsgPort based on InetPortNumber"""
    defaultValue = 3386


_CGgsnSANotifCsgPort_Type.__name__ = "InetPortNumber"
_CGgsnSANotifCsgPort_Object = MibScalar
cGgsnSANotifCsgPort = _CGgsnSANotifCsgPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 4, 5),
    _CGgsnSANotifCsgPort_Type()
)
cGgsnSANotifCsgPort.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnSANotifCsgPort.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSANotifCsgPort.setDescription("This object indicates the port number of the CSG group.")
_CGgsnSANotifCsgName_Type = SnmpAdminString
_CGgsnSANotifCsgName_Object = MibScalar
cGgsnSANotifCsgName = _CGgsnSANotifCsgName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 1, 4, 6),
    _CGgsnSANotifCsgName_Type()
)
cGgsnSANotifCsgName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnSANotifCsgName.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSANotifCsgName.setDescription("This object indicates the CSG group name in cGgsnSACsgEntry.")
_CGgsnSAMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
cGgsnSAMIBNotificationPrefix = _CGgsnSAMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 2)
)
_CGgsnSANotifications_ObjectIdentity = ObjectIdentity
cGgsnSANotifications = _CGgsnSANotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 2, 0)
)
_CGgsnSAMIBConformance_ObjectIdentity = ObjectIdentity
cGgsnSAMIBConformance = _CGgsnSAMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3)
)
_CGgsnSAMIBCompliances_ObjectIdentity = ObjectIdentity
cGgsnSAMIBCompliances = _CGgsnSAMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 1)
)
_CGgsnSAMIBGroups_ObjectIdentity = ObjectIdentity
cGgsnSAMIBGroups = _CGgsnSAMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2)
)
cGgsnSACsgEntry.registerAugmentions(
    ("CISCO-GGSN-SERVICE-AWARE-MIB",
     "cggsnSACsgStatisticsEntry")
)
cggsnSACsgStatisticsEntry.setIndexNames(*cGgsnSACsgEntry.getIndexNames())

# Managed Objects groups

cGgsnSAConfigurationsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2, 1)
)
cGgsnSAConfigurationsGroup.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaRowStatus"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaAuthorization"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaCcfh"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaDestinationRealm"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaSessionFailover"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaTxTimeout"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaTriggerSgsnChange"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaTriggerQosChange"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaClci"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAServiceAware"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgRowStatus"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgRealAddressType"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgRealAddress1"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgRealAddress2"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgVirtualAddressType"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgVirtualAddress"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgPort"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQuotaServerRowStatus"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQuotaServerInterface"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQuotaServerCsgGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQuotaServerEchoInterval"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQuotaServerN3Requests"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQuotaServerT3Response"))
)
if mibBuilder.loadTexts:
    cGgsnSAConfigurationsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAConfigurationsGroup.setDescription("A collection of objects representing configurations on GGSN.")

cGgsnSAStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2, 2)
)
cGgsnSAStatisticsGroup.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgOutboundMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgOutboundOctets"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgInboundMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgInboundOctets"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgServiceAuthReqs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgServiceAuthResps"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgServiceReAuthReqs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgQuotaReturns"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgQuotaReturnReqs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgQuotaPushResps"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgServiceStopMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgServiceStopReqs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgQuotaPushMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgQuotaPushRsps"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgGtpAcks"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsRcvdRequests"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsRcvdResponses"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsSentRequests"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsSentResponses"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsRcvdPathRequests"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsRcvdPathResponses"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsSentPathRequests"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsSentPathResponses"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsRcvdNegativeResponses"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsRequestsUnreplied"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsSeqnumFailures"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsDroppedMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsUnknownMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsUnknownResponses"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsIEErrorMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsBadSrcAddressMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsVersionUnSupportedMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsMandTlvMissingMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsMandTlvIncorrectMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsInvalidMsgFormats"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsNoResponseToMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANumServiceAwareApns"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalGgsnEvents"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalCsgEvents"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalDccaEvents"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalCreatedCategories"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalCreatedSyncObjs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACategoryFsmRtnErrors"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalServiceAuthMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalServiceStopMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalQuotaGranted"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalBlackListCategories"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalRAREvents"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalDeletePdps"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAFinalConvertToPostpaidPdps"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalGgsnFailures"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalCsgFailures"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalDccaFailures"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalDeletedCategories"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalDeletedSyncObjects"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalQuotaPushAcks"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalServiceReAuthMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalQuotaReturns"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalTerminateCategories"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalUnknownCategories"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalRatingChanges"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalPostpaidConversions"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalDummyQuotas"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalPrepaidUsers"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalPostpaidUsers"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSARejDccaFailures"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSARejCsgFailures"))
)
if mibBuilder.loadTexts:
    cGgsnSAStatisticsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSAStatisticsGroup.setDescription("A collection of objects related with statistics.")

cGgsnSANotifInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2, 4)
)
cGgsnSANotifInfoGroup.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgRealAddressType"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgRealAddress"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgVirtualAddrType"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgVirtualAddress"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgPort"))
)
if mibBuilder.loadTexts:
    cGgsnSANotifInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSANotifInfoGroup.setDescription("A collection of objects representing the Notif info on GGSN.")

cGgsnSANotifMgmtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2, 5)
)
cGgsnSANotifMgmtGroup.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgNotifEnabled"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaNotifEnabled"))
)
if mibBuilder.loadTexts:
    cGgsnSANotifMgmtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSANotifMgmtGroup.setDescription("A collection of objects related with notification management on GGSN.")

cGgsnSAExtConfigurationsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2, 6)
)
cGgsnSAExtConfigurationsGroup.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaTriggerPlmnChange"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaTriggerRatChange"))
)
if mibBuilder.loadTexts:
    cGgsnSAExtConfigurationsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAExtConfigurationsGroup.setDescription("A collection of objects representing configurations on GGSN.")

cGgsnSAExtConfigurationsGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2, 7)
)
cGgsnSAExtConfigurationsGroupSup1.setObjects(
    ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaTriggerUserLocChange")
)
if mibBuilder.loadTexts:
    cGgsnSAExtConfigurationsGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAExtConfigurationsGroupSup1.setDescription("A collection of objects representing configurations on GGSN.")

cGgsnSAConfigurationsGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2, 8)
)
cGgsnSAConfigurationsGroupSup1.setObjects(
    ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQuotaServerSvcMsgEnabled")
)
if mibBuilder.loadTexts:
    cGgsnSAConfigurationsGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAConfigurationsGroupSup1.setDescription("This object group representing the supplementary group of cGgsnSAConfigurationsGroup.")

cGgsnSAConfigurationsGroupR100 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2, 9)
)
cGgsnSAConfigurationsGroupR100.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgAaaAcctGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgPathState"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgNumPdps"))
)
if mibBuilder.loadTexts:
    cGgsnSAConfigurationsGroupR100.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAConfigurationsGroupR100.setDescription("A collection of Service Aware configuration objects added for GGSN R10.0.")

cGgsnSAStatisticsGroupR100 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2, 10)
)
cGgsnSAStatisticsGroupR100.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsRcvdRequests"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsRcvdResponses"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsSentRequests"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsSentResponses"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsRcvdPathRequests"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsRcvdPathResponses"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsSentPathRequests"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsSentPathResponses"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsRcvdNegativeResponses"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsRequestsUnreplied"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsSeqnumFailures"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsDroppedMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsUnknownMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsUnknownResponses"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsIEErrorMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsBadSrcAddressMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsVersionUnSupportedMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsMandTlvMissingMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsMandTlvIncorrectMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsInvalidMsgFormats"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAQsNoResponseToMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANumServiceAwareApns"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalGgsnEvents"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalCsgEvents"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalDccaEvents"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalCreatedCategories"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalCreatedSyncObjs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACategoryFsmRtnErrors"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalServiceAuthMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalServiceStopMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalQuotaGranted"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalBlackListCategories"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalRAREvents"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalDeletePdps"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAFinalConvertToPostpaidPdps"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalGgsnFailures"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalCsgFailures"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalDccaFailures"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalDeletedCategories"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalDeletedSyncObjects"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalQuotaPushAcks"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalServiceReAuthMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalQuotaReturns"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalTerminateCategories"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalUnknownCategories"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalRatingChanges"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalPostpaidConversions"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalDummyQuotas"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalPrepaidUsers"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSATotalPostpaidUsers"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSARejDccaFailures"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSARejCsgFailures"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsOutboundMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsOutboundOctets"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsInboundMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsInboundOctets"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsServiceAuthReqs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsServiceAuthResps"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsServiceReAuthReqs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsQuotaReturns"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsQuotaReturnReqs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsQuotaReturnAccept"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsServiceStopMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsServiceStopReqs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsQuotaPushMsgs"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsQuotaPushRsps"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStatsGtpAcks"))
)
if mibBuilder.loadTexts:
    cGgsnSAStatisticsGroupR100.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSAStatisticsGroupR100.setDescription("A collection of objects related with statistics for GGSN R10.0.")

cGgsnSANotifInfoGroupR100 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2, 11)
)
cGgsnSANotifInfoGroupR100.setObjects(
    ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgName")
)
if mibBuilder.loadTexts:
    cGgsnSANotifInfoGroupR100.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSANotifInfoGroupR100.setDescription("A collection of objects representing the Notif info added for GGSN R10.0.")


# Notification objects

cGgsnSACsgStateUpNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 2, 0, 1)
)
cGgsnSACsgStateUpNotif.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgRealAddressType"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgRealAddress"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgVirtualAddrType"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgVirtualAddress"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgPort"))
)
if mibBuilder.loadTexts:
    cGgsnSACsgStateUpNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnSACsgStateUpNotif.setDescription("This notification is generated when CSG state goes up. This notification is deprecated and replaced by cGgsnSACsgR100StateUpNotif.")

cGgsnSACsgStateDownNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 2, 0, 2)
)
cGgsnSACsgStateDownNotif.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgRealAddressType"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgRealAddress"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgVirtualAddrType"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgVirtualAddress"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgPort"))
)
if mibBuilder.loadTexts:
    cGgsnSACsgStateDownNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnSACsgStateDownNotif.setDescription("This notification is generated when CSG state goes down. This notification is deprecated and replaced by cGgsnSACsgR100StateDownNotif.")

cGgsnSADccaEndUsrServDeniedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 2, 0, 3)
)
cGgsnSADccaEndUsrServDeniedNotif.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnNotifPdpImsi"),
        ("CISCO-GGSN-MIB", "cGgsnNotifPdpMsisdn"))
)
if mibBuilder.loadTexts:
    cGgsnSADccaEndUsrServDeniedNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnSADccaEndUsrServDeniedNotif.setDescription("This notification is generated when the credit- control server denies the service request due to service restrictions. On reception of this notif on category level, the CLCI-C shall discard all future user traffic for that category on that PDP context and not attempt to ask for more quotas during the same PDP context.")

cGgsnSADccaCreditLimReachedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 2, 0, 4)
)
cGgsnSADccaCreditLimReachedNotif.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnNotifPdpImsi"),
        ("CISCO-GGSN-MIB", "cGgsnNotifPdpMsisdn"))
)
if mibBuilder.loadTexts:
    cGgsnSADccaCreditLimReachedNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnSADccaCreditLimReachedNotif.setDescription("This notification is generated when the credit limit is reached. The credit-control server denies the service request since the end user's account could not cover the requested service. Client shall behave exactly as with cGgsnSADccaEndUsrServDeniedNotif.")

cGgsnSADccaUserUnknownNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 2, 0, 5)
)
cGgsnSADccaUserUnknownNotif.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnNotifPdpImsi"),
        ("CISCO-GGSN-MIB", "cGgsnNotifPdpMsisdn"))
)
if mibBuilder.loadTexts:
    cGgsnSADccaUserUnknownNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnSADccaUserUnknownNotif.setDescription("This notification is generated when the specified end user is unknown in the credit-control server. Such permanent failures cause the client to enter the Idle state. The client shall reject or terminate the PDP context depending on whether the result code was received in a CCA (Initial) or CCA (Update).")

cGgsnSADccaRatingFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 2, 0, 6)
)
cGgsnSADccaRatingFailed.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnNotifPdpImsi"),
        ("CISCO-GGSN-MIB", "cGgsnNotifPdpMsisdn"))
)
if mibBuilder.loadTexts:
    cGgsnSADccaRatingFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnSADccaRatingFailed.setDescription("This notification is generated when the credit-control server cannot rate the service request, due to insufficient rating input, incorrect AVP combination or due to an AVP or an AVP value that is not recognized or supported in the rating.")

cGgsnSADccaAuthRejectedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 2, 0, 7)
)
cGgsnSADccaAuthRejectedNotif.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnNotifPdpImsi"),
        ("CISCO-GGSN-MIB", "cGgsnNotifPdpMsisdn"))
)
if mibBuilder.loadTexts:
    cGgsnSADccaAuthRejectedNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnSADccaAuthRejectedNotif.setDescription("This notification is generated when credit-control server failed in authorization of end user. The PDP context is deleted and category is blacklisted.")

cGgsnSACsgR100StateUpNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 2, 0, 8)
)
cGgsnSACsgR100StateUpNotif.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgName"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgRealAddressType"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgRealAddress"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgVirtualAddrType"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgVirtualAddress"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgPort"))
)
if mibBuilder.loadTexts:
    cGgsnSACsgR100StateUpNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnSACsgR100StateUpNotif.setDescription("This notification is generated when CSG state goes up. The objects in the varbind list represents - cGgsnSANotifCsgName: CSG group Name. cGgsnSANotifCsgRealAddressType: Type of CSG group real IP address. cGgsnSANotifCsgRealAddress: Real IP address of the CSG group. cGgsnSANotifCsgVirtualAddrType: Type of CSG group virtual IP address. cGgsnSANotifCsgVirtualAddress: Virtual IP address of the CSG group. cGgsnSANotifCsgPort: CSG group port number.")

cGgsnSACsgR100StateDownNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 2, 0, 9)
)
cGgsnSACsgR100StateDownNotif.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgName"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgRealAddressType"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgRealAddress"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgVirtualAddrType"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgVirtualAddress"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifCsgPort"))
)
if mibBuilder.loadTexts:
    cGgsnSACsgR100StateDownNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnSACsgR100StateDownNotif.setDescription("This notification is generated when CSG state goes down. The objects in the varbind list represents - cGgsnSANotifCsgName: CSG group Name. cGgsnSANotifCsgRealAddressType: Type of CSG group real IP address. cGgsnSANotifCsgRealAddress: Real IP address of the CSG group. cGgsnSANotifCsgVirtualAddrType: Type of CSG group virtual IP address. cGgsnSANotifCsgVirtualAddress: Virtual IP address of the CSG group. cGgsnSANotifCsgPort: CSG group port number.")


# Notifications groups

cGgsnSANotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2, 3)
)
cGgsnSANotifGroup.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStateUpNotif"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgStateDownNotif"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaEndUsrServDeniedNotif"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaCreditLimReachedNotif"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaUserUnknownNotif"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaRatingFailed"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaAuthRejectedNotif"))
)
if mibBuilder.loadTexts:
    cGgsnSANotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnSANotifGroup.setDescription("A collection of Notifications.")

cGgsnSANotifGroupR100 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 2, 12)
)
cGgsnSANotifGroupR100.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaEndUsrServDeniedNotif"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaCreditLimReachedNotif"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaUserUnknownNotif"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaRatingFailed"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSADccaAuthRejectedNotif"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgR100StateUpNotif"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSACsgR100StateDownNotif"))
)
if mibBuilder.loadTexts:
    cGgsnSANotifGroupR100.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnSANotifGroupR100.setDescription("A collection of Notifications included in GGSN R10.0 release.")


# Agent capabilities


# Module compliance

cGgsnSAMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 1, 1)
)
cGgsnSAMIBCompliance.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAConfigurationsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAStatisticsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifInfoGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifMgmtGroup"))
)
if mibBuilder.loadTexts:
    cGgsnSAMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnSAMIBCompliance.setDescription("The compliance statements for entities which implement the CISCO GGSN SERVICE AWARE MIB. This is deprecated by cGgsnSAMIBComplianceRev1.")

cGgsnSAMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 1, 2)
)
cGgsnSAMIBComplianceRev1.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAConfigurationsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAExtConfigurationsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAStatisticsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifInfoGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifMgmtGroup"))
)
if mibBuilder.loadTexts:
    cGgsnSAMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnSAMIBComplianceRev1.setDescription("The compliance statements for entities which implement the CISCO GGSN SERVICE AWARE MIB. This is deprecated by cGgsnSAMIBComplianceRev2.")

cGgsnSAMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 1, 3)
)
cGgsnSAMIBComplianceRev2.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAConfigurationsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAExtConfigurationsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAExtConfigurationsGroupSup1"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAStatisticsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifInfoGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifMgmtGroup"))
)
if mibBuilder.loadTexts:
    cGgsnSAMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnSAMIBComplianceRev2.setDescription("The compliance statements for entities which implement the CISCO GGSN SERVICE AWARE MIB. This is deprecated by cGgsnSAMIBComplianceRev3.")

cGgsnSAMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 1, 4)
)
cGgsnSAMIBComplianceRev3.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAConfigurationsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAExtConfigurationsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAExtConfigurationsGroupSup1"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAStatisticsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifInfoGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifMgmtGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAConfigurationsGroupSup1"))
)
if mibBuilder.loadTexts:
    cGgsnSAMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnSAMIBComplianceRev3.setDescription("The compliance statements for entities which implement the CISCO GGSN SERVICE AWARE MIB. This is deprecated and superceded by cGgsnSAMIBComplianceRev4.")

cGgsnSAMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 497, 3, 1, 5)
)
cGgsnSAMIBComplianceRev4.setObjects(
      *(("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAConfigurationsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAExtConfigurationsGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAExtConfigurationsGroupSup1"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifInfoGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifMgmtGroup"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAConfigurationsGroupSup1"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAConfigurationsGroupR100"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSAStatisticsGroupR100"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifInfoGroupR100"),
        ("CISCO-GGSN-SERVICE-AWARE-MIB", "cGgsnSANotifGroupR100"))
)
if mibBuilder.loadTexts:
    cGgsnSAMIBComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnSAMIBComplianceRev4.setDescription("The compliance statements for entities which implement the CISCO GGSN SERVICE AWARE MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GGSN-SERVICE-AWARE-MIB",
    **{"CGgsnCsgPathState": CGgsnCsgPathState,
       "cGgsnSAMIB": cGgsnSAMIB,
       "cGgsnSAMIBObjects": cGgsnSAMIBObjects,
       "cGgsnSAStatistics": cGgsnSAStatistics,
       "cGgsnSACsgStatistics": cGgsnSACsgStatistics,
       "cGgsnSACsgOutboundMsgs": cGgsnSACsgOutboundMsgs,
       "cGgsnSACsgOutboundOctets": cGgsnSACsgOutboundOctets,
       "cGgsnSACsgInboundMsgs": cGgsnSACsgInboundMsgs,
       "cGgsnSACsgInboundOctets": cGgsnSACsgInboundOctets,
       "cGgsnSACsgServiceAuthReqs": cGgsnSACsgServiceAuthReqs,
       "cGgsnSACsgServiceAuthResps": cGgsnSACsgServiceAuthResps,
       "cGgsnSACsgServiceReAuthReqs": cGgsnSACsgServiceReAuthReqs,
       "cGgsnSACsgQuotaReturns": cGgsnSACsgQuotaReturns,
       "cGgsnSACsgQuotaReturnReqs": cGgsnSACsgQuotaReturnReqs,
       "cGgsnSACsgQuotaPushResps": cGgsnSACsgQuotaPushResps,
       "cGgsnSACsgServiceStopMsgs": cGgsnSACsgServiceStopMsgs,
       "cGgsnSACsgServiceStopReqs": cGgsnSACsgServiceStopReqs,
       "cGgsnSACsgQuotaPushMsgs": cGgsnSACsgQuotaPushMsgs,
       "cGgsnSACsgQuotaPushRsps": cGgsnSACsgQuotaPushRsps,
       "cGgsnSACsgGtpAcks": cGgsnSACsgGtpAcks,
       "cggsnSACsgStatisticsTable": cggsnSACsgStatisticsTable,
       "cggsnSACsgStatisticsEntry": cggsnSACsgStatisticsEntry,
       "cGgsnSACsgStatsOutboundMsgs": cGgsnSACsgStatsOutboundMsgs,
       "cGgsnSACsgStatsOutboundOctets": cGgsnSACsgStatsOutboundOctets,
       "cGgsnSACsgStatsInboundMsgs": cGgsnSACsgStatsInboundMsgs,
       "cGgsnSACsgStatsInboundOctets": cGgsnSACsgStatsInboundOctets,
       "cGgsnSACsgStatsServiceAuthReqs": cGgsnSACsgStatsServiceAuthReqs,
       "cGgsnSACsgStatsServiceAuthResps": cGgsnSACsgStatsServiceAuthResps,
       "cGgsnSACsgStatsServiceReAuthReqs": cGgsnSACsgStatsServiceReAuthReqs,
       "cGgsnSACsgStatsQuotaReturns": cGgsnSACsgStatsQuotaReturns,
       "cGgsnSACsgStatsQuotaReturnReqs": cGgsnSACsgStatsQuotaReturnReqs,
       "cGgsnSACsgStatsQuotaReturnAccept": cGgsnSACsgStatsQuotaReturnAccept,
       "cGgsnSACsgStatsServiceStopMsgs": cGgsnSACsgStatsServiceStopMsgs,
       "cGgsnSACsgStatsServiceStopReqs": cGgsnSACsgStatsServiceStopReqs,
       "cGgsnSACsgStatsQuotaPushMsgs": cGgsnSACsgStatsQuotaPushMsgs,
       "cGgsnSACsgStatsQuotaPushRsps": cGgsnSACsgStatsQuotaPushRsps,
       "cGgsnSACsgStatsGtpAcks": cGgsnSACsgStatsGtpAcks,
       "cGgsnSAQuotaServerStatistics": cGgsnSAQuotaServerStatistics,
       "cGgsnSAQsRcvdRequests": cGgsnSAQsRcvdRequests,
       "cGgsnSAQsRcvdResponses": cGgsnSAQsRcvdResponses,
       "cGgsnSAQsSentRequests": cGgsnSAQsSentRequests,
       "cGgsnSAQsSentResponses": cGgsnSAQsSentResponses,
       "cGgsnSAQsRcvdPathRequests": cGgsnSAQsRcvdPathRequests,
       "cGgsnSAQsRcvdPathResponses": cGgsnSAQsRcvdPathResponses,
       "cGgsnSAQsSentPathRequests": cGgsnSAQsSentPathRequests,
       "cGgsnSAQsSentPathResponses": cGgsnSAQsSentPathResponses,
       "cGgsnSAQsRcvdNegativeResponses": cGgsnSAQsRcvdNegativeResponses,
       "cGgsnSAQsRequestsUnreplied": cGgsnSAQsRequestsUnreplied,
       "cGgsnSAQsSeqnumFailures": cGgsnSAQsSeqnumFailures,
       "cGgsnSAQsDroppedMsgs": cGgsnSAQsDroppedMsgs,
       "cGgsnSAQsUnknownMsgs": cGgsnSAQsUnknownMsgs,
       "cGgsnSAQsUnknownResponses": cGgsnSAQsUnknownResponses,
       "cGgsnSAQsIEErrorMsgs": cGgsnSAQsIEErrorMsgs,
       "cGgsnSAQsBadSrcAddressMsgs": cGgsnSAQsBadSrcAddressMsgs,
       "cGgsnSAQsVersionUnSupportedMsgs": cGgsnSAQsVersionUnSupportedMsgs,
       "cGgsnSAQsMandTlvMissingMsgs": cGgsnSAQsMandTlvMissingMsgs,
       "cGgsnSAQsMandTlvIncorrectMsgs": cGgsnSAQsMandTlvIncorrectMsgs,
       "cGgsnSAQsInvalidMsgFormats": cGgsnSAQsInvalidMsgFormats,
       "cGgsnSAQsNoResponseToMsgs": cGgsnSAQsNoResponseToMsgs,
       "cGgsnSAServiceAwareStatistics": cGgsnSAServiceAwareStatistics,
       "cGgsnSANumServiceAwareApns": cGgsnSANumServiceAwareApns,
       "cGgsnSATotalGgsnEvents": cGgsnSATotalGgsnEvents,
       "cGgsnSATotalCsgEvents": cGgsnSATotalCsgEvents,
       "cGgsnSATotalDccaEvents": cGgsnSATotalDccaEvents,
       "cGgsnSATotalCreatedCategories": cGgsnSATotalCreatedCategories,
       "cGgsnSATotalCreatedSyncObjs": cGgsnSATotalCreatedSyncObjs,
       "cGgsnSACategoryFsmRtnErrors": cGgsnSACategoryFsmRtnErrors,
       "cGgsnSATotalServiceAuthMsgs": cGgsnSATotalServiceAuthMsgs,
       "cGgsnSATotalServiceStopMsgs": cGgsnSATotalServiceStopMsgs,
       "cGgsnSATotalQuotaGranted": cGgsnSATotalQuotaGranted,
       "cGgsnSATotalBlackListCategories": cGgsnSATotalBlackListCategories,
       "cGgsnSATotalRAREvents": cGgsnSATotalRAREvents,
       "cGgsnSATotalDeletePdps": cGgsnSATotalDeletePdps,
       "cGgsnSAFinalConvertToPostpaidPdps": cGgsnSAFinalConvertToPostpaidPdps,
       "cGgsnSATotalGgsnFailures": cGgsnSATotalGgsnFailures,
       "cGgsnSATotalCsgFailures": cGgsnSATotalCsgFailures,
       "cGgsnSATotalDccaFailures": cGgsnSATotalDccaFailures,
       "cGgsnSATotalDeletedCategories": cGgsnSATotalDeletedCategories,
       "cGgsnSATotalDeletedSyncObjects": cGgsnSATotalDeletedSyncObjects,
       "cGgsnSATotalQuotaPushAcks": cGgsnSATotalQuotaPushAcks,
       "cGgsnSATotalServiceReAuthMsgs": cGgsnSATotalServiceReAuthMsgs,
       "cGgsnSATotalQuotaReturns": cGgsnSATotalQuotaReturns,
       "cGgsnSATotalTerminateCategories": cGgsnSATotalTerminateCategories,
       "cGgsnSATotalUnknownCategories": cGgsnSATotalUnknownCategories,
       "cGgsnSATotalRatingChanges": cGgsnSATotalRatingChanges,
       "cGgsnSATotalPostpaidConversions": cGgsnSATotalPostpaidConversions,
       "cGgsnSATotalDummyQuotas": cGgsnSATotalDummyQuotas,
       "cGgsnSATotalPrepaidUsers": cGgsnSATotalPrepaidUsers,
       "cGgsnSATotalPostpaidUsers": cGgsnSATotalPostpaidUsers,
       "cGgsnSARejDccaFailures": cGgsnSARejDccaFailures,
       "cGgsnSARejCsgFailures": cGgsnSARejCsgFailures,
       "cGgsnSANotifMgmt": cGgsnSANotifMgmt,
       "cGgsnSACsgNotifEnabled": cGgsnSACsgNotifEnabled,
       "cGgsnSADccaNotifEnabled": cGgsnSADccaNotifEnabled,
       "cGgsnSAConfigurations": cGgsnSAConfigurations,
       "cGgsnSAServiceAware": cGgsnSAServiceAware,
       "cGgsnSADccaProfileTable": cGgsnSADccaProfileTable,
       "cGgsnSADccaProfileEntry": cGgsnSADccaProfileEntry,
       "cGgsnSADccaProfileName": cGgsnSADccaProfileName,
       "cGgsnSADccaAuthorization": cGgsnSADccaAuthorization,
       "cGgsnSADccaCcfh": cGgsnSADccaCcfh,
       "cGgsnSADccaDestinationRealm": cGgsnSADccaDestinationRealm,
       "cGgsnSADccaSessionFailover": cGgsnSADccaSessionFailover,
       "cGgsnSADccaTxTimeout": cGgsnSADccaTxTimeout,
       "cGgsnSADccaTriggerSgsnChange": cGgsnSADccaTriggerSgsnChange,
       "cGgsnSADccaTriggerQosChange": cGgsnSADccaTriggerQosChange,
       "cGgsnSADccaRowStatus": cGgsnSADccaRowStatus,
       "cGgsnSADccaTriggerPlmnChange": cGgsnSADccaTriggerPlmnChange,
       "cGgsnSADccaTriggerRatChange": cGgsnSADccaTriggerRatChange,
       "cGgsnSADccaTriggerUserLocChange": cGgsnSADccaTriggerUserLocChange,
       "cGgsnSADccaClci": cGgsnSADccaClci,
       "cGgsnSACsgTable": cGgsnSACsgTable,
       "cGgsnSACsgEntry": cGgsnSACsgEntry,
       "cGgsnSACsgGroupName": cGgsnSACsgGroupName,
       "cGgsnSACsgRealAddressType": cGgsnSACsgRealAddressType,
       "cGgsnSACsgRealAddress1": cGgsnSACsgRealAddress1,
       "cGgsnSACsgRealAddress2": cGgsnSACsgRealAddress2,
       "cGgsnSACsgVirtualAddressType": cGgsnSACsgVirtualAddressType,
       "cGgsnSACsgVirtualAddress": cGgsnSACsgVirtualAddress,
       "cGgsnSACsgPort": cGgsnSACsgPort,
       "cGgsnSACsgRowStatus": cGgsnSACsgRowStatus,
       "cGgsnSACsgAaaAcctGroup": cGgsnSACsgAaaAcctGroup,
       "cGgsnSACsgPathState": cGgsnSACsgPathState,
       "cGgsnSACsgNumPdps": cGgsnSACsgNumPdps,
       "cGgsnSAQuotaServerTable": cGgsnSAQuotaServerTable,
       "cGgsnSAQuotaServerEntry": cGgsnSAQuotaServerEntry,
       "cGgsnSAQuotaServerName": cGgsnSAQuotaServerName,
       "cGgsnSAQuotaServerInterface": cGgsnSAQuotaServerInterface,
       "cGgsnSAQuotaServerCsgGroup": cGgsnSAQuotaServerCsgGroup,
       "cGgsnSAQuotaServerEchoInterval": cGgsnSAQuotaServerEchoInterval,
       "cGgsnSAQuotaServerN3Requests": cGgsnSAQuotaServerN3Requests,
       "cGgsnSAQuotaServerT3Response": cGgsnSAQuotaServerT3Response,
       "cGgsnSAQuotaServerRowStatus": cGgsnSAQuotaServerRowStatus,
       "cGgsnSAQuotaServerSvcMsgEnabled": cGgsnSAQuotaServerSvcMsgEnabled,
       "cGgsnSANotifInfo": cGgsnSANotifInfo,
       "cGgsnSANotifCsgRealAddressType": cGgsnSANotifCsgRealAddressType,
       "cGgsnSANotifCsgRealAddress": cGgsnSANotifCsgRealAddress,
       "cGgsnSANotifCsgVirtualAddrType": cGgsnSANotifCsgVirtualAddrType,
       "cGgsnSANotifCsgVirtualAddress": cGgsnSANotifCsgVirtualAddress,
       "cGgsnSANotifCsgPort": cGgsnSANotifCsgPort,
       "cGgsnSANotifCsgName": cGgsnSANotifCsgName,
       "cGgsnSAMIBNotificationPrefix": cGgsnSAMIBNotificationPrefix,
       "cGgsnSANotifications": cGgsnSANotifications,
       "cGgsnSACsgStateUpNotif": cGgsnSACsgStateUpNotif,
       "cGgsnSACsgStateDownNotif": cGgsnSACsgStateDownNotif,
       "cGgsnSADccaEndUsrServDeniedNotif": cGgsnSADccaEndUsrServDeniedNotif,
       "cGgsnSADccaCreditLimReachedNotif": cGgsnSADccaCreditLimReachedNotif,
       "cGgsnSADccaUserUnknownNotif": cGgsnSADccaUserUnknownNotif,
       "cGgsnSADccaRatingFailed": cGgsnSADccaRatingFailed,
       "cGgsnSADccaAuthRejectedNotif": cGgsnSADccaAuthRejectedNotif,
       "cGgsnSACsgR100StateUpNotif": cGgsnSACsgR100StateUpNotif,
       "cGgsnSACsgR100StateDownNotif": cGgsnSACsgR100StateDownNotif,
       "cGgsnSAMIBConformance": cGgsnSAMIBConformance,
       "cGgsnSAMIBCompliances": cGgsnSAMIBCompliances,
       "cGgsnSAMIBCompliance": cGgsnSAMIBCompliance,
       "cGgsnSAMIBComplianceRev1": cGgsnSAMIBComplianceRev1,
       "cGgsnSAMIBComplianceRev2": cGgsnSAMIBComplianceRev2,
       "cGgsnSAMIBComplianceRev3": cGgsnSAMIBComplianceRev3,
       "cGgsnSAMIBComplianceRev4": cGgsnSAMIBComplianceRev4,
       "cGgsnSAMIBGroups": cGgsnSAMIBGroups,
       "cGgsnSAConfigurationsGroup": cGgsnSAConfigurationsGroup,
       "cGgsnSAStatisticsGroup": cGgsnSAStatisticsGroup,
       "cGgsnSANotifGroup": cGgsnSANotifGroup,
       "cGgsnSANotifInfoGroup": cGgsnSANotifInfoGroup,
       "cGgsnSANotifMgmtGroup": cGgsnSANotifMgmtGroup,
       "cGgsnSAExtConfigurationsGroup": cGgsnSAExtConfigurationsGroup,
       "cGgsnSAExtConfigurationsGroupSup1": cGgsnSAExtConfigurationsGroupSup1,
       "cGgsnSAConfigurationsGroupSup1": cGgsnSAConfigurationsGroupSup1,
       "cGgsnSAConfigurationsGroupR100": cGgsnSAConfigurationsGroupR100,
       "cGgsnSAStatisticsGroupR100": cGgsnSAStatisticsGroupR100,
       "cGgsnSANotifInfoGroupR100": cGgsnSANotifInfoGroupR100,
       "cGgsnSANotifGroupR100": cGgsnSANotifGroupR100}
)
