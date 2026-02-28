# SNMP MIB module (CISCO-GGSN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GGSN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:29:39 2026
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

(cGtpPathAddress,
 cGtpPathAddressType,
 cGtpPathPort) = mibBuilder.importSymbols(
    "CISCO-GTP-MIB",
    "cGtpPathAddress",
    "cGtpPathAddressType",
    "cGtpPathPort")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoAlarmSeverity,
 CiscoInetAddressMask) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoAlarmSeverity",
    "CiscoInetAddressMask")

(InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifIndex")

(InetAddress,
 InetAddressDNS,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressDNS",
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
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

cGgsnMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240)
)
if mibBuilder.loadTexts:
    cGgsnMIB.setRevisions(
        ("2012-05-04 00:00",
         "2012-01-11 00:00",
         "2011-03-21 00:00",
         "2011-03-01 00:00",
         "2010-03-23 00:00",
         "2010-02-19 00:00",
         "2008-11-03 00:00",
         "2008-02-04 00:00",
         "2006-10-05 00:00",
         "2006-03-30 09:00",
         "2005-08-24 18:00",
         "2005-01-04 18:00",
         "2004-11-23 01:00",
         "2004-02-23 01:00",
         "2003-12-31 01:00",
         "2001-12-08 15:00")
    )
if mibBuilder.loadTexts:
    cGgsnMIB.setLastUpdated("201205040000Z")
if mibBuilder.loadTexts:
    cGgsnMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cGgsnMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    cGgsnMIB.setDescription("This MIB module manages the Gateway GPRS Support Node (GGSN) devices. A GGSN device provides interworking with external packet-data network of a particular GPRS service provider. It provides a combination of IP routing and GPRS specific functionality to support mobile users. GTP version1 is introduced in UMTS release 99 and Cisco GGSN will support both GTP version 1 (GTP v1) and version zero (GTP v0) simultaneously. GTP v1 supports multiple PDP contexts sharing one IP address. TFTs are introduced to achieve this. Each TFT is associated with a PDP context and there may exist one PDP context without TFT amongst all PDP contexts sharing the same IP address. Each TFT has one to eight packet filters each assigned with a precedence index. These packet filters are evaluated one at a time against the packet header information in sequence of their precedence index. A match is claimed if all the filters are matched and the PDP context that the TFT belongs to will be selected, else the checks are performed against the filters of another PDP context. If the packet header doesn't contain any TFT packet filter information, then the PDP context without the TFT is selected for further processing. Note on notifications: When an alarm occurs on the device, if the alarm's severity is higher than the severity filter threshold, a notification is generated by the device; and if cGgsnNotifEnabled is 'true', then the device's SNMP-engine configuration will be searched to determine where to send the notification. Acronyms and terms: APN Access Point Name CSG Content Service Gateway CDR Charging Data Record DCCA Diameter Credit Control Application ETSI European Telecommunications Standards Institute GGSN Gateway GPRS Support Node GPRS General Packet Radio Service GSM Global System for Mobile communication GTP GPRS Tunneling Protocol G-PDU GTP PDU IE Information Element MS Mobile Station MSISDN Mobile Station ISDN number PDP Packet Data Protocol PDU Protocol Data Unit PLMN Public Land Mobile Network SGSN Serving GPRS support Node SLB Server Load Balancing TFT Traffic Flow Template T-PDU the payload of G-PDU UMTS Universal Mobile Telecommunications System IMS IP Multimedia Subsystem COPS Common Open Policy Service protocol PEP Policy Enforcement Point PDF Policy Decision Function P-CSCF Proxy Call Session Control Function PLMN Public Land Mobile Network QS Quota Server UE User Equipment REFERENCE [1] GSM 03.60: Digital cellular telecommunications system (Phase 2+); General Packet Radio Service (GPRS); Service description; Stage 2. V7.1.0 [2] GSM 09.60: Digital cellular telecommunication system (Phase 2+); General Packet Radio Service (GPRS); GPRS Tunnelling Protocol (GTP) across Gn and Gp Interface. V7.3.0 [3] 3GPP; Technical Specification Group Services and System Aspects; QoS Concept and Architecture. 3G TS 23.107 v3.2.0. [4] 3GPP; Technical Specification Group Core Network; General Packet Radio Service(GPRS); GPRS Tunnelling Protocol (GTP) across Gn and Gp Interface (Release 1999). 3G TS 29.060 v3.5.0. [5] 3GPP: Technical Specification Group Core Network; Policy control over Go interface (Release 5). 3GPP TS 29.207 V5.2.0")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CGgsnMIBObjects_ObjectIdentity = ObjectIdentity
cGgsnMIBObjects = _CGgsnMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1)
)
_CGgsnStatistics_ObjectIdentity = ObjectIdentity
cGgsnStatistics = _CGgsnStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1)
)
_CGgsnSentSigMessages_Type = Counter32
_CGgsnSentSigMessages_Object = MibScalar
cGgsnSentSigMessages = _CGgsnSentSigMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 1),
    _CGgsnSentSigMessages_Type()
)
cGgsnSentSigMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSentSigMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSentSigMessages.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnSentSigMessages.setDescription("The number of GTPv0 and GTPv1 signalling messages sent. Trigger Condition: This counter is updated whenever a GTPv0 and GTPv1 signalling messages is sent out, including retries.")
_CGgsnReceivedSigMessages_Type = Counter32
_CGgsnReceivedSigMessages_Object = MibScalar
cGgsnReceivedSigMessages = _CGgsnReceivedSigMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 2),
    _CGgsnReceivedSigMessages_Type()
)
cGgsnReceivedSigMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnReceivedSigMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnReceivedSigMessages.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnReceivedSigMessages.setDescription("The number of GTPv0 and GTPv1 signalling messages received. Trigger Condition: This counter is updated whenever a GTPv0 and GTPv1 signalling message is received.")
_CGgsnUnexpectedSigMessages_Type = Counter32
_CGgsnUnexpectedSigMessages_Object = MibScalar
cGgsnUnexpectedSigMessages = _CGgsnUnexpectedSigMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 3),
    _CGgsnUnexpectedSigMessages_Type()
)
cGgsnUnexpectedSigMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnUnexpectedSigMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnUnexpectedSigMessages.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnUnexpectedSigMessages.setDescription("The number of unexpected GTP signalling messages received. Trigger Condition: This counter is updated whenever an unexpected Signalling message is received. Condition includes, a) A Response message for which there is no corresponding outstanding Request. b) A GTP control plane message a GSN is not expected to handle (such as a PDU Notification Request received by a GGSN). c) Charging messages in GTP path and vice-versa. d) LFN bit not being set when CG path uses short-header and vice-versa.")
_CGgsnSentGPDUs_Type = Counter32
_CGgsnSentGPDUs_Object = MibScalar
cGgsnSentGPDUs = _CGgsnSentGPDUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 4),
    _CGgsnSentGPDUs_Type()
)
cGgsnSentGPDUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSentGPDUs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSentGPDUs.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnSentGPDUs.setDescription("The number of G-PDU messages sent. Trigger Condition: This counter is updated whenever a G-PDU is sent out by the GGSN.")
_CGgsnReceivedGPDUs_Type = Counter32
_CGgsnReceivedGPDUs_Object = MibScalar
cGgsnReceivedGPDUs = _CGgsnReceivedGPDUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 5),
    _CGgsnReceivedGPDUs_Type()
)
cGgsnReceivedGPDUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnReceivedGPDUs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnReceivedGPDUs.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnReceivedGPDUs.setDescription("The number of G-PDU messages received. Trigger Condition: This counter is incremented for each G-PDU received.")
_CGgsnSentGPDUOctets_Type = Counter32
_CGgsnSentGPDUOctets_Object = MibScalar
cGgsnSentGPDUOctets = _CGgsnSentGPDUOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 6),
    _CGgsnSentGPDUOctets_Type()
)
cGgsnSentGPDUOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSentGPDUOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSentGPDUOctets.setUnits("bytes")
if mibBuilder.loadTexts:
    cGgsnSentGPDUOctets.setDescription("The number of total bytes sent in G-PDU messages. Trigger Condition: This counter is updated whenever a G-PDU is sent out by the GGSN.")
_CGgsnReceivedGPDUOctets_Type = Counter32
_CGgsnReceivedGPDUOctets_Object = MibScalar
cGgsnReceivedGPDUOctets = _CGgsnReceivedGPDUOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 7),
    _CGgsnReceivedGPDUOctets_Type()
)
cGgsnReceivedGPDUOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnReceivedGPDUOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnReceivedGPDUOctets.setUnits("bytes")
if mibBuilder.loadTexts:
    cGgsnReceivedGPDUOctets.setDescription("The number of total bytes received in G-PDU messages. Trigger Condition: This counter is incremented for each G-PDU received.")
_CGgsnUnexpectedGPDUs_Type = Counter32
_CGgsnUnexpectedGPDUs_Object = MibScalar
cGgsnUnexpectedGPDUs = _CGgsnUnexpectedGPDUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 8),
    _CGgsnUnexpectedGPDUs_Type()
)
cGgsnUnexpectedGPDUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnUnexpectedGPDUs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnUnexpectedGPDUs.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnUnexpectedGPDUs.setDescription("The number of unexpected G-PDU messages, for example, non existent PDP contexts and ACL denial. Trigger Condition: This counter is updated whenever an unexpected G-PDU message is received. Conditions include, a) G-PDU for a non existent PDP. b) ACL denial.")
_CGgsnActivationRejectedPdps_Type = Counter32
_CGgsnActivationRejectedPdps_Object = MibScalar
cGgsnActivationRejectedPdps = _CGgsnActivationRejectedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 9),
    _CGgsnActivationRejectedPdps_Type()
)
cGgsnActivationRejectedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnActivationRejectedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnActivationRejectedPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnActivationRejectedPdps.setDescription("The number of PDP contexts that the activation request was rejected. Trigger Condition: This counter is updated when a PDP activation request is rejected. The cause for rejection can be a) Resource limitations like max PDP limit is reached, Out of memory. b) Config restrictions like trying to create NIPDP on an APN on which the same is disabled, c) Creating secondary contexts on PPP/PPP-Regen PDPs.")
_CGgsnOutOfResourcePdps_Type = Counter32
_CGgsnOutOfResourcePdps_Object = MibScalar
cGgsnOutOfResourcePdps = _CGgsnOutOfResourcePdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 10),
    _CGgsnOutOfResourcePdps_Type()
)
cGgsnOutOfResourcePdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnOutOfResourcePdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnOutOfResourcePdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnOutOfResourcePdps.setDescription("The number of PDP contexts that the activation request rejected due to the GGSN running out of resources for transmitting GTP packets. Examples: - Out of memory; - The number of PDPs on GGSN reached limit; - all dynamic PDP address are occupied; Trigger Condition: a) Out of memory. b) Number of PDPs on GGSN reached limit. c) Number of of PPP-regen PDPs reaches max limit. d) All dynamic PDP address are occupied. e) Incorrect configs for create pdp req. f) Qos negotiation fails. g) Create PDP req received for non-transparent APN but no radius server is present for authorization. h) Attempt to create a PDP with IP address that is already in use. i) Attempt to create a PPP-Regen PDP but the vtemplate for PPP-regen is not properly configured or VPDN configs are not proper. j) Number of pending signalling messages that needs to be processed by the GGSN is beyond the max limit(100).")
_CGgsnParserErrorMessages_Type = Counter32
_CGgsnParserErrorMessages_Object = MibScalar
cGgsnParserErrorMessages = _CGgsnParserErrorMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 11),
    _CGgsnParserErrorMessages_Type()
)
cGgsnParserErrorMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnParserErrorMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnParserErrorMessages.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnParserErrorMessages.setDescription("The number of GTP messages received with wrong value. It includes the following cases: - mandatory and optional information element in the GTP packet is duplicated, missing, unknown, incorrect or out of order. - the GTP message is too short to hold the GTP header for the supported version. - the GTP messages running an unsupported version of GTP. - Unknown GTP message type. Trigger Condition: This counter is triggered when a signalling message is received with parsing related errors such as missing/unknown/invalid/unexpected/duplicate mandatory/optional IE's in the messages.")
_CGgsnTotalCreatedPdps_Type = Counter32
_CGgsnTotalCreatedPdps_Object = MibScalar
cGgsnTotalCreatedPdps = _CGgsnTotalCreatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 12),
    _CGgsnTotalCreatedPdps_Type()
)
cGgsnTotalCreatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnTotalCreatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnTotalCreatedPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnTotalCreatedPdps.setDescription("This object represents the total number of PDP contexts created. Trigger Condition: This counter is updated whenever a PDP context is created. This includes static, dynamic, IP, PPP, network init PDPs.")
_CGgsnTotalDeletedPdps_Type = Counter32
_CGgsnTotalDeletedPdps_Object = MibScalar
cGgsnTotalDeletedPdps = _CGgsnTotalDeletedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 13),
    _CGgsnTotalDeletedPdps_Type()
)
cGgsnTotalDeletedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnTotalDeletedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnTotalDeletedPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnTotalDeletedPdps.setDescription("This object represents the total number of PDP contexts deleted. Trigger Condition: This counter is updated whenever a PDP context is deleted. This includes static, dynamic, IP, PPP, network init PDPs.")
_CGgsnTotalNetworkInitPdps_Type = Counter32
_CGgsnTotalNetworkInitPdps_Object = MibScalar
cGgsnTotalNetworkInitPdps = _CGgsnTotalNetworkInitPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 14),
    _CGgsnTotalNetworkInitPdps_Type()
)
cGgsnTotalNetworkInitPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnTotalNetworkInitPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnTotalNetworkInitPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnTotalNetworkInitPdps.setDescription("This object represents the total number of PDP contexts activated by the GGSN that were initiated by the PDN. Trigger Condition: This counter will be updated on successful creation of network initiated PDP.")
_CGgsnTotalPppPdpsCreated_Type = Counter32
_CGgsnTotalPppPdpsCreated_Object = MibScalar
cGgsnTotalPppPdpsCreated = _CGgsnTotalPppPdpsCreated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 15),
    _CGgsnTotalPppPdpsCreated_Type()
)
cGgsnTotalPppPdpsCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnTotalPppPdpsCreated.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnTotalPppPdpsCreated.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnTotalPppPdpsCreated.setDescription("This object represents the total number of PPP PDP contexts created. Trigger Condition: This counter is updated whenever a PPP PDP context is created.")
_CGgsnTotalPppPdpsDeleted_Type = Counter32
_CGgsnTotalPppPdpsDeleted_Object = MibScalar
cGgsnTotalPppPdpsDeleted = _CGgsnTotalPppPdpsDeleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 16),
    _CGgsnTotalPppPdpsDeleted_Type()
)
cGgsnTotalPppPdpsDeleted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnTotalPppPdpsDeleted.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnTotalPppPdpsDeleted.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnTotalPppPdpsDeleted.setDescription("This object represents the total number of PPP PDP contexts deleted. Trigger Condition: This counter is updated whenever a PPP PDP context is deleted.")
_CGgsnOutOfResourcePppRegenPdps_Type = Counter32
_CGgsnOutOfResourcePppRegenPdps_Object = MibScalar
cGgsnOutOfResourcePppRegenPdps = _CGgsnOutOfResourcePppRegenPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 17),
    _CGgsnOutOfResourcePppRegenPdps_Type()
)
cGgsnOutOfResourcePppRegenPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnOutOfResourcePppRegenPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnOutOfResourcePppRegenPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnOutOfResourcePppRegenPdps.setDescription("This object represents the total number of create PDP context and delete PDP context requests rejected due to unavailable resource on the GGSN for PPP regeneration. Trigger Condition: a) Out of memory. b) Number of PPP-regen PDPs reaches max limit. c) All dynamic PDP address are occupied. d) Attempt to create a PPP-Regen PDP but the vtemplate for PPP-regen is not properly configured or VPDN configs are not proper.")
_CGgsnDroppedPppRegenPdps_Type = Counter32
_CGgsnDroppedPppRegenPdps_Object = MibScalar
cGgsnDroppedPppRegenPdps = _CGgsnDroppedPppRegenPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 18),
    _CGgsnDroppedPppRegenPdps_Type()
)
cGgsnDroppedPppRegenPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnDroppedPppRegenPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnDroppedPppRegenPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnDroppedPppRegenPdps.setDescription("This object represents the total number of create PDP context and delete PDP context requests that were dropped due to the threshold limit being reached for maximum number of PPP regeneration sessions allowed on the GGSN. Trigger Condition: This counter is updated when a new PPP regen PDP activation request is received by GGSN and max allowed PPP Regen session is reached.")
_CGgsnTftSemanticErrorPdps_Type = Counter32
_CGgsnTftSemanticErrorPdps_Object = MibScalar
cGgsnTftSemanticErrorPdps = _CGgsnTftSemanticErrorPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 19),
    _CGgsnTftSemanticErrorPdps_Type()
)
cGgsnTftSemanticErrorPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnTftSemanticErrorPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnTftSemanticErrorPdps.setReference("3GPP; Technical Specification Group Core Network; General Packet Radio Service(GPRS); GPRS Tunnelling Protocol (GTP) across Gn and Gp Interface (Release 1999). 3G TS 29.060 v3.5.0.")
if mibBuilder.loadTexts:
    cGgsnTftSemanticErrorPdps.setDescription("This object represents the total number of received PDP context messages that had TFTs with semantic errors. Trigger Condition: This counter is triggered by the create, update PDP context request message.")
_CGgsnTftSyntacticErrorPdps_Type = Counter32
_CGgsnTftSyntacticErrorPdps_Object = MibScalar
cGgsnTftSyntacticErrorPdps = _CGgsnTftSyntacticErrorPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 20),
    _CGgsnTftSyntacticErrorPdps_Type()
)
cGgsnTftSyntacticErrorPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnTftSyntacticErrorPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnTftSyntacticErrorPdps.setReference("3GPP; Technical Specification Group Core Network; General Packet Radio Service(GPRS); GPRS Tunnelling Protocol (GTP) across Gn and Gp Interface (Release 1999). 3G TS 29.060 v3.5.0.")
if mibBuilder.loadTexts:
    cGgsnTftSyntacticErrorPdps.setDescription("This object represents the total number of received PDP context messages that had TFTs with syntactic errors. Trigger Condition: This counter is triggered by the create, update PDP context request message.")
_CGgsnPktFilterSemanticErrorPdps_Type = Counter32
_CGgsnPktFilterSemanticErrorPdps_Object = MibScalar
cGgsnPktFilterSemanticErrorPdps = _CGgsnPktFilterSemanticErrorPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 21),
    _CGgsnPktFilterSemanticErrorPdps_Type()
)
cGgsnPktFilterSemanticErrorPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnPktFilterSemanticErrorPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPktFilterSemanticErrorPdps.setReference("3GPP; Technical Specification Group Core Network; General Packet Radio Service(GPRS); GPRS Tunnelling Protocol (GTP) across Gn and Gp Interface (Release 1999). 3G TS 29.060 v3.5.0.")
if mibBuilder.loadTexts:
    cGgsnPktFilterSemanticErrorPdps.setDescription("This object represents the total number of received PDP context messages that had packet filters with semantic errors. Trigger Condition: This counter is triggered by the create, update PDP context request message.")
_CGgsnPktFilterSyntacticErrorPdps_Type = Counter32
_CGgsnPktFilterSyntacticErrorPdps_Object = MibScalar
cGgsnPktFilterSyntacticErrorPdps = _CGgsnPktFilterSyntacticErrorPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 22),
    _CGgsnPktFilterSyntacticErrorPdps_Type()
)
cGgsnPktFilterSyntacticErrorPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnPktFilterSyntacticErrorPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPktFilterSyntacticErrorPdps.setReference("3GPP; Technical Specification Group Core Network; General Packet Radio Service(GPRS); GPRS Tunnelling Protocol (GTP) across Gn and Gp Interface (Release 1999). 3G TS 29.060 v3.5.0.")
if mibBuilder.loadTexts:
    cGgsnPktFilterSyntacticErrorPdps.setDescription("This object represents the total number of received PDP context messages that had packet filters with syntactic errors. Trigger Condition: This counter is triggered by the create, update PDP context request message.")
_CGgsnHCSentGPDUOctets_Type = Counter64
_CGgsnHCSentGPDUOctets_Object = MibScalar
cGgsnHCSentGPDUOctets = _CGgsnHCSentGPDUOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 23),
    _CGgsnHCSentGPDUOctets_Type()
)
cGgsnHCSentGPDUOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnHCSentGPDUOctets.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHCSentGPDUOctets.setUnits("bytes")
if mibBuilder.loadTexts:
    cGgsnHCSentGPDUOctets.setDescription("The number of total bytes sent in G-PDU messages. Trigger Condition: This counter is updated whenever a G-PDU is sent out by the GGSN.")
_CGgsnHCReceivedGPDUOctets_Type = Counter64
_CGgsnHCReceivedGPDUOctets_Object = MibScalar
cGgsnHCReceivedGPDUOctets = _CGgsnHCReceivedGPDUOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 24),
    _CGgsnHCReceivedGPDUOctets_Type()
)
cGgsnHCReceivedGPDUOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnHCReceivedGPDUOctets.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHCReceivedGPDUOctets.setUnits("bytes")
if mibBuilder.loadTexts:
    cGgsnHCReceivedGPDUOctets.setDescription("The number of total bytes received in G-PDU messages. Trigger Condition: This counter is incremented for each G-PDU received.")
_CGgsnPdpsRejStatistics_ObjectIdentity = ObjectIdentity
cGgsnPdpsRejStatistics = _CGgsnPdpsRejStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25)
)
_CGgsnVersionNotSupportedRejPdps_Type = Counter32
_CGgsnVersionNotSupportedRejPdps_Object = MibScalar
cGgsnVersionNotSupportedRejPdps = _CGgsnVersionNotSupportedRejPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25, 1),
    _CGgsnVersionNotSupportedRejPdps_Type()
)
cGgsnVersionNotSupportedRejPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnVersionNotSupportedRejPdps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnVersionNotSupportedRejPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnVersionNotSupportedRejPdps.setDescription("The number of PDP contexts that were rejected due to the cause of Version Not Supported. Trigger Condition: This counter is triggered by create/update PDP / PPP PDP context request message. This object is deprecated by cGgsnVersionNotSupportedMsgs.")
_CGgsnUnkownMessageRejPdps_Type = Counter32
_CGgsnUnkownMessageRejPdps_Object = MibScalar
cGgsnUnkownMessageRejPdps = _CGgsnUnkownMessageRejPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25, 2),
    _CGgsnUnkownMessageRejPdps_Type()
)
cGgsnUnkownMessageRejPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnUnkownMessageRejPdps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnUnkownMessageRejPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnUnkownMessageRejPdps.setDescription("The number of PDP contexts that were rejected due to the cause of Unknown Message. Trigger Condition: This counter is triggered by create/update PDP / PPP PDP context request message. This object is deprecated by cGgsnUnkownGtpMsgs.")
_CGgsnMsgTooShortRejPdps_Type = Counter32
_CGgsnMsgTooShortRejPdps_Object = MibScalar
cGgsnMsgTooShortRejPdps = _CGgsnMsgTooShortRejPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25, 3),
    _CGgsnMsgTooShortRejPdps_Type()
)
cGgsnMsgTooShortRejPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnMsgTooShortRejPdps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnMsgTooShortRejPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnMsgTooShortRejPdps.setDescription("The number of PDP contexts that were rejected due to the cause of Message Too Short. Trigger Condition: This counter is triggered by create/update PDP / PPP PDP context request message. This object is deprecated by cGgsnTooShortMsgs.")
_CGgsnMandIeMissingRejPdps_Type = Counter32
_CGgsnMandIeMissingRejPdps_Object = MibScalar
cGgsnMandIeMissingRejPdps = _CGgsnMandIeMissingRejPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25, 4),
    _CGgsnMandIeMissingRejPdps_Type()
)
cGgsnMandIeMissingRejPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnMandIeMissingRejPdps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnMandIeMissingRejPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnMandIeMissingRejPdps.setDescription("The number of PDP contexts that were rejected due to the cause of Mandatory IE Missing. Trigger Condition: This counter is triggered by create/update PDP / PPP PDP context request message. This object is deprecated by cGgsnMandIeMissingMsgs.")
_CGgsnMandIeIncorrectRejPdps_Type = Counter32
_CGgsnMandIeIncorrectRejPdps_Object = MibScalar
cGgsnMandIeIncorrectRejPdps = _CGgsnMandIeIncorrectRejPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25, 5),
    _CGgsnMandIeIncorrectRejPdps_Type()
)
cGgsnMandIeIncorrectRejPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnMandIeIncorrectRejPdps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnMandIeIncorrectRejPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnMandIeIncorrectRejPdps.setDescription("The number of PDP contexts that were rejected due to the cause of Mandatory IE Incorrect. Trigger Condition: This counter is triggered by create/update PDP / PPP PDP context request message. This object is deprecated by cGgsnMandIeIncorrectMsgs.")
_CGgsnOptIeInvalidRejPdps_Type = Counter32
_CGgsnOptIeInvalidRejPdps_Object = MibScalar
cGgsnOptIeInvalidRejPdps = _CGgsnOptIeInvalidRejPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25, 6),
    _CGgsnOptIeInvalidRejPdps_Type()
)
cGgsnOptIeInvalidRejPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnOptIeInvalidRejPdps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnOptIeInvalidRejPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnOptIeInvalidRejPdps.setDescription("The number of PDP contexts that rejected due to the cause of Optional IE Invalid. Trigger Condition: This counter is triggered by create/update PDP / PPP PDP context request message. This object is deprecated by cGgsnOptIeInvalidMsgs.")
_CGgsnIeUnknownRejPdps_Type = Counter32
_CGgsnIeUnknownRejPdps_Object = MibScalar
cGgsnIeUnknownRejPdps = _CGgsnIeUnknownRejPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25, 7),
    _CGgsnIeUnknownRejPdps_Type()
)
cGgsnIeUnknownRejPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnIeUnknownRejPdps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnIeUnknownRejPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnIeUnknownRejPdps.setDescription("The number of PDP contexts that rejected due to the cause of IE Unknown. Trigger Condition: This counter is triggered by create/update PDP / PPP PDP context request message. This object is deprecated by cGgsnIeUnknownMsgs.")
_CGgsnIeOutOfOrderRejPdps_Type = Counter32
_CGgsnIeOutOfOrderRejPdps_Object = MibScalar
cGgsnIeOutOfOrderRejPdps = _CGgsnIeOutOfOrderRejPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25, 8),
    _CGgsnIeOutOfOrderRejPdps_Type()
)
cGgsnIeOutOfOrderRejPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnIeOutOfOrderRejPdps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnIeOutOfOrderRejPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnIeOutOfOrderRejPdps.setDescription("The number of PDP contexts that rejected due to the cause of IE Out of Order. Trigger Condition: This counter is triggered by create/update PDP / PPP PDP context request message. This object is deprecated by cGgsnIeOutOfOrderMsgs.")
_CGgsnIeUnexpectedRejPdps_Type = Counter32
_CGgsnIeUnexpectedRejPdps_Object = MibScalar
cGgsnIeUnexpectedRejPdps = _CGgsnIeUnexpectedRejPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25, 9),
    _CGgsnIeUnexpectedRejPdps_Type()
)
cGgsnIeUnexpectedRejPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnIeUnexpectedRejPdps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnIeUnexpectedRejPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnIeUnexpectedRejPdps.setDescription("The number of PDP contexts that rejected due to the cause of IE Unexpected. Trigger Condition: This counter is triggered by create/update PDP / PPP PDP context request message. This object is deprecated by cGgsnIeUnexpectedMsgs.")
_CGgsnIeDuplicatedRejPdps_Type = Counter32
_CGgsnIeDuplicatedRejPdps_Object = MibScalar
cGgsnIeDuplicatedRejPdps = _CGgsnIeDuplicatedRejPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25, 10),
    _CGgsnIeDuplicatedRejPdps_Type()
)
cGgsnIeDuplicatedRejPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnIeDuplicatedRejPdps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnIeDuplicatedRejPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnIeDuplicatedRejPdps.setDescription("The number of PDP contexts that rejected due to the cause of IE Duplicated. Trigger Condition: This counter is triggered by create/update PDP / PPP PDP context request message. This object is deprecated by cGgsnIeDuplicatedMsgs.")
_CGgsnOptIeIncorrectRejPdps_Type = Counter32
_CGgsnOptIeIncorrectRejPdps_Object = MibScalar
cGgsnOptIeIncorrectRejPdps = _CGgsnOptIeIncorrectRejPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25, 11),
    _CGgsnOptIeIncorrectRejPdps_Type()
)
cGgsnOptIeIncorrectRejPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnOptIeIncorrectRejPdps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnOptIeIncorrectRejPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnOptIeIncorrectRejPdps.setDescription("The number of PDP contexts that rejected due to the cause of Optional IE Incorrect. Trigger Condition: This counter is triggered by create/update PDP / PPP PDP context request message. This object is deprecated by cGgsnOptIeIncorrectMsgs.")
_CGgsnPdpWithoutTftExistsRejPdps_Type = Counter32
_CGgsnPdpWithoutTftExistsRejPdps_Object = MibScalar
cGgsnPdpWithoutTftExistsRejPdps = _CGgsnPdpWithoutTftExistsRejPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 25, 12),
    _CGgsnPdpWithoutTftExistsRejPdps_Type()
)
cGgsnPdpWithoutTftExistsRejPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnPdpWithoutTftExistsRejPdps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdpWithoutTftExistsRejPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnPdpWithoutTftExistsRejPdps.setDescription("The number of PDP contexts that are rejected due to the cause of PDP context without TFT already exists. Trigger Condition: This counter is triggered by create/update PDP / PPP PDP context request message. This object is deprecated by cGgsnPdpWithoutTftExistsPdps.")
_CGgsnSgsnStatTable_Object = MibTable
cGgsnSgsnStatTable = _CGgsnSgsnStatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 26)
)
if mibBuilder.loadTexts:
    cGgsnSgsnStatTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSgsnStatTable.setDescription("This table has the statistics of the interface (Gi, Gn, Gp) upstream and downstream traffic per SGSN for a configurable duration set in cGgsnThruputIntervalOne and cGgsnThruputIntervalTwo. Creation of row(s) will happen when there is a valid value set to cGgsnThruputIntervalOne or cGgsnThruputIntervalTwo and when a PATH is established. Deletion of row(s) will happen when either the PATH gets removed or the throughput intervals(cGgsnThruputIntervalOne, cGgsnThruputIntervalTwo) is unset.")
_CGgsnSgsnStatEntry_Object = MibTableRow
cGgsnSgsnStatEntry = _CGgsnSgsnStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 26, 1)
)
cGgsnSgsnStatEntry.setIndexNames(
    (0, "CISCO-GTP-MIB", "cGtpPathAddressType"),
    (0, "CISCO-GTP-MIB", "cGtpPathAddress"),
    (0, "CISCO-GTP-MIB", "cGtpPathPort"),
    (0, "CISCO-GGSN-MIB", "cGgsnSgsnThruPutInterval"),
)
if mibBuilder.loadTexts:
    cGgsnSgsnStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSgsnStatEntry.setDescription("An entry in this table.")


class _CGgsnSgsnThruPutInterval_Type(Integer32):
    """Custom type cGgsnSgsnThruPutInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CGgsnSgsnThruPutInterval_Type.__name__ = "Integer32"
_CGgsnSgsnThruPutInterval_Object = MibTableColumn
cGgsnSgsnThruPutInterval = _CGgsnSgsnThruPutInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 26, 1, 1),
    _CGgsnSgsnThruPutInterval_Type()
)
cGgsnSgsnThruPutInterval.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnSgsnThruPutInterval.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSgsnThruPutInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnSgsnThruPutInterval.setDescription("This object should be one of the values set in the objects cGgsnThruputIntervalOne or cGgsnThruputIntervalTwo except for value '0', which means the throughput collection is disabled.")


class _CGgsnSgsnThruPutLastCollected_Type(Integer32):
    """Custom type cGgsnSgsnThruPutLastCollected based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CGgsnSgsnThruPutLastCollected_Type.__name__ = "Integer32"
_CGgsnSgsnThruPutLastCollected_Object = MibTableColumn
cGgsnSgsnThruPutLastCollected = _CGgsnSgsnThruPutLastCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 26, 1, 2),
    _CGgsnSgsnThruPutLastCollected_Type()
)
cGgsnSgsnThruPutLastCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSgsnThruPutLastCollected.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSgsnThruPutLastCollected.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnSgsnThruPutLastCollected.setDescription("This object represents the delta value between the time when this data is collected and the time it is been retrieved.")
_CGgsnSgsnUpStreamPktCnt_Type = Gauge32
_CGgsnSgsnUpStreamPktCnt_Object = MibTableColumn
cGgsnSgsnUpStreamPktCnt = _CGgsnSgsnUpStreamPktCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 26, 1, 3),
    _CGgsnSgsnUpStreamPktCnt_Type()
)
cGgsnSgsnUpStreamPktCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSgsnUpStreamPktCnt.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSgsnUpStreamPktCnt.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnSgsnUpStreamPktCnt.setDescription("This object represents the total number of upstream packets sent on this SGSN data path. Data flow from MS to PDN is considered to be upstream traffic. When the throughput intervals (cGgsnThruputIntervalOne or cGgsnThruputIntervalTwo) is set to some valid value this object is set to '0' (meaning, a fresh throughput collection is started). Until the first expiry of the throughput interval , this object will be '0'. On further periodic expiry, the throughput upstream packet count per SGSN is collected and updated to this object")
_CGgsnSgsnUpStreamByteCnt_Type = Gauge32
_CGgsnSgsnUpStreamByteCnt_Object = MibTableColumn
cGgsnSgsnUpStreamByteCnt = _CGgsnSgsnUpStreamByteCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 26, 1, 4),
    _CGgsnSgsnUpStreamByteCnt_Type()
)
cGgsnSgsnUpStreamByteCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSgsnUpStreamByteCnt.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSgsnUpStreamByteCnt.setUnits("bytes")
if mibBuilder.loadTexts:
    cGgsnSgsnUpStreamByteCnt.setDescription("This object represents the total number of upstream bytes sent on this SGSN data path. Data flow from MS to PDN is considered to be upstream traffic. When the throughput intervals (cGgsnThruputIntervalOne or cGgsnThruputIntervalTwo) is set to some valid value this object is set to '0' (meaning, a fresh throughput collection is started). Until the first expiry of the throughput interval , this object will be '0'. On further periodic expiry, the throughput upstream byte count per SGSN is collected and updated to this object")
_CGgsnSgsnDownStreamPktCnt_Type = Gauge32
_CGgsnSgsnDownStreamPktCnt_Object = MibTableColumn
cGgsnSgsnDownStreamPktCnt = _CGgsnSgsnDownStreamPktCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 26, 1, 5),
    _CGgsnSgsnDownStreamPktCnt_Type()
)
cGgsnSgsnDownStreamPktCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSgsnDownStreamPktCnt.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSgsnDownStreamPktCnt.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnSgsnDownStreamPktCnt.setDescription("This object represents the total number of downstream packets sent on this SGSN data path. Data flow from PDN to MS is considered to be downstream traffic. When the throughput interval (cGgsnThruputIntervalOne or cGgsnThruputIntervalTwo) is set to some valid value, this object is set to '0' (meaning, a fresh throughput collection is started). Until the first expiry of the throughput interval , this object will be '0'. On further periodic expiry, the throughput downstream packet count per SGSN is collected and updated to this object.")
_CGgsnSgsnDownStreamByteCnt_Type = Gauge32
_CGgsnSgsnDownStreamByteCnt_Object = MibTableColumn
cGgsnSgsnDownStreamByteCnt = _CGgsnSgsnDownStreamByteCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 26, 1, 6),
    _CGgsnSgsnDownStreamByteCnt_Type()
)
cGgsnSgsnDownStreamByteCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSgsnDownStreamByteCnt.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSgsnDownStreamByteCnt.setUnits("bytes")
if mibBuilder.loadTexts:
    cGgsnSgsnDownStreamByteCnt.setDescription("This object represents the total number of downstream bytes sent on this SGSN data path. Data flow from PDN to MS is considered to be downstream traffic. When the throughput interval (cGgsnThruputIntervalOne or cGgsnThruputIntervalTwo) is set to some valid value, this object is set to '0' (meaning, a fresh throughput collection is started). Until the first expiry of the throughput interval , this object will be '0'. On further periodic expiry, the throughput downstream byte count per SGSN is collected and updated to this object.")
_CGgsnRedundancyStatistics_ObjectIdentity = ObjectIdentity
cGgsnRedundancyStatistics = _CGgsnRedundancyStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 27)
)
_CGgsnTotalMessages_Type = Counter32
_CGgsnTotalMessages_Object = MibScalar
cGgsnTotalMessages = _CGgsnTotalMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 27, 1),
    _CGgsnTotalMessages_Type()
)
cGgsnTotalMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnTotalMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnTotalMessages.setDescription("This counter will maintain the count of total number of messages of all kind. Trigger Condition: The counter is increamented whenever a redundancy message is sent.")
_CGgsnContextSetupMessages_Type = Counter32
_CGgsnContextSetupMessages_Object = MibScalar
cGgsnContextSetupMessages = _CGgsnContextSetupMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 27, 2),
    _CGgsnContextSetupMessages_Type()
)
cGgsnContextSetupMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnContextSetupMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnContextSetupMessages.setDescription("The PDP context is check pointed to standby only after it goes to active. This object is a counter, which maintains the total count of PDP context setup messages. Trigger Condition: This counter is updated whenever a PDP context setup message is check pointed to standby.")
_CGgsnContextModifyMessages_Type = Counter32
_CGgsnContextModifyMessages_Object = MibScalar
cGgsnContextModifyMessages = _CGgsnContextModifyMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 27, 3),
    _CGgsnContextModifyMessages_Type()
)
cGgsnContextModifyMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnContextModifyMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnContextModifyMessages.setDescription("For modify or update PDP context, the categories get affected and new quota is assigned to them. This new info must be check pointed to the standby. This object maintains the total number of context modify messages which are check pointed to standby. Trigger Condition: This counter is incremented whenever a context modify message is check pointed to standby.")
_CGgsnContextRemoveMessages_Type = Counter32
_CGgsnContextRemoveMessages_Object = MibScalar
cGgsnContextRemoveMessages = _CGgsnContextRemoveMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 27, 4),
    _CGgsnContextRemoveMessages_Type()
)
cGgsnContextRemoveMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnContextRemoveMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnContextRemoveMessages.setDescription("When the PDP context is deleted, deletion event is check pointed to the standby, so that the corresponding backup context deleted as well. This object will maintain the total number of context removed messages which are check pointed to standby. Trigger Condition: The counter is incremented for every context remove message, which is check pointed.")
_CGgsnPathSetupMessages_Type = Counter32
_CGgsnPathSetupMessages_Object = MibScalar
cGgsnPathSetupMessages = _CGgsnPathSetupMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 27, 5),
    _CGgsnPathSetupMessages_Type()
)
cGgsnPathSetupMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnPathSetupMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPathSetupMessages.setDescription("Messages (of any kind PDP create/delete etc)indicate the presence of other GSN. Path is setup between the GSNs when they transmit the messages. This object contains the number of path setup messages between SGSN and GGSN. Trigger Condition: This counter is updated for every path setup messages sent.")
_CGgsnPathModifyMessages_Type = Counter32
_CGgsnPathModifyMessages_Object = MibScalar
cGgsnPathModifyMessages = _CGgsnPathModifyMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 27, 6),
    _CGgsnPathModifyMessages_Type()
)
cGgsnPathModifyMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnPathModifyMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPathModifyMessages.setDescription("This object will contain the total number of path Modify messages. The IE recovery count is used to indicate restart of other GSN. Any change related to path or GSN will be check pointed to standby. Trigger Condition: This counter is incremented for every change related to path.")
_CGgsnPathRemoveMessages_Type = Counter32
_CGgsnPathRemoveMessages_Object = MibScalar
cGgsnPathRemoveMessages = _CGgsnPathRemoveMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 27, 7),
    _CGgsnPathRemoveMessages_Type()
)
cGgsnPathRemoveMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnPathRemoveMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPathRemoveMessages.setDescription("This object will keep track of all the messages which are responsible for path removal between the GSNs. As long as context remain established, the path between the GSNs is alive. In an instant where the last context is released and the echo timer is not enabled, the path timer is started within which the PDP context is expected to keep the path live, when the timer expires, path is Removed. Trigger Condition: This timer is triggered when the path between the GSNs is removed.")
_CGgsnCGFReadyMessages_Type = Counter32
_CGgsnCGFReadyMessages_Object = MibScalar
cGgsnCGFReadyMessages = _CGgsnCGFReadyMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 27, 8),
    _CGgsnCGFReadyMessages_Type()
)
cGgsnCGFReadyMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnCGFReadyMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnCGFReadyMessages.setDescription("The charging information are sent from GGSN to charging gateway. GTP' protocol is used between them. This object will consists of total number of CGF ready messages. Trigger Condition: The counter is incremented when CGF ready message is check pointed to standby.")
_CGgsnCGFModifyMessages_Type = Counter32
_CGgsnCGFModifyMessages_Object = MibScalar
cGgsnCGFModifyMessages = _CGgsnCGFModifyMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 27, 9),
    _CGgsnCGFModifyMessages_Type()
)
cGgsnCGFModifyMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnCGFModifyMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnCGFModifyMessages.setDescription("Significant information related to change in state of CGF must be check pointed to GGSN. This object indicates the total number of CGF modify messages recieved. Trigger condition: This counter is triggered when there is a change in CGF state.")
_CGgsnCGFRemoveMessages_Type = Counter32
_CGgsnCGFRemoveMessages_Object = MibScalar
cGgsnCGFRemoveMessages = _CGgsnCGFRemoveMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 27, 10),
    _CGgsnCGFRemoveMessages_Type()
)
cGgsnCGFRemoveMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnCGFRemoveMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnCGFRemoveMessages.setDescription("This object maintains the count for all the messages responsible for CGF removal Trigger Condition: This counter is triggered when context is deleted.")
_CGgsnInternalStateMsgs_Type = Counter32
_CGgsnInternalStateMsgs_Object = MibScalar
cGgsnInternalStateMsgs = _CGgsnInternalStateMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 27, 11),
    _CGgsnInternalStateMsgs_Type()
)
cGgsnInternalStateMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnInternalStateMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnInternalStateMsgs.setDescription("The GGSN certain information which are sent out to other GSN's (SGSN) and CGF. On failover these information must be consistent. Information like, IE recovery count sent to the other GSN's for path management, local record sequence number and charging ID etc. Trigger Condition: The counter is incremented for each of these kind of messages.")
_CGgsnSlbCacFailures_Type = Counter32
_CGgsnSlbCacFailures_Object = MibScalar
cGgsnSlbCacFailures = _CGgsnSlbCacFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 28),
    _CGgsnSlbCacFailures_Type()
)
cGgsnSlbCacFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSlbCacFailures.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbCacFailures.setDescription("This object will keep track of number of CAC Failure notifications sent to SLB. Trigger Condition: The counter is incremented whenever GGSN sends CAC failure notification to SLB.")
_CGgsnSlbSessionFailures_Type = Counter32
_CGgsnSlbSessionFailures_Object = MibScalar
cGgsnSlbSessionFailures = _CGgsnSlbSessionFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 29),
    _CGgsnSlbSessionFailures_Type()
)
cGgsnSlbSessionFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSlbSessionFailures.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbSessionFailures.setDescription("This object will keep track of number of Session failure notifications sent to SLB. Trigger Condition: The counter is incremented whenever GGSN sends Session failure notification to SLB.")
_CGgsnTotalCreatedIpv6Pdps_Type = Counter32
_CGgsnTotalCreatedIpv6Pdps_Object = MibScalar
cGgsnTotalCreatedIpv6Pdps = _CGgsnTotalCreatedIpv6Pdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 30),
    _CGgsnTotalCreatedIpv6Pdps_Type()
)
cGgsnTotalCreatedIpv6Pdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnTotalCreatedIpv6Pdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnTotalCreatedIpv6Pdps.setUnits("PDPs")
if mibBuilder.loadTexts:
    cGgsnTotalCreatedIpv6Pdps.setDescription("This object represents the total number of successfully created ipv6 PDP contexts. Trigger Condition: The counter is incremented whenever a ipv6 PDP context is created. This includes static, dynamic, IP PDPs.")
_CGgsnTotalDeletedIpv6Pdps_Type = Counter32
_CGgsnTotalDeletedIpv6Pdps_Object = MibScalar
cGgsnTotalDeletedIpv6Pdps = _CGgsnTotalDeletedIpv6Pdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 31),
    _CGgsnTotalDeletedIpv6Pdps_Type()
)
cGgsnTotalDeletedIpv6Pdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnTotalDeletedIpv6Pdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnTotalDeletedIpv6Pdps.setUnits("PDPs")
if mibBuilder.loadTexts:
    cGgsnTotalDeletedIpv6Pdps.setDescription("This object represents the total number of ipv6 PDP contexts deleted. Trigger Condition: The counter is incremented whenever a ipv6 PDP context is deleted. This includes static, dynamic, IP, PPP PDPs.")
_CGgsnTotalRejectedIpv6Pdps_Type = Counter32
_CGgsnTotalRejectedIpv6Pdps_Object = MibScalar
cGgsnTotalRejectedIpv6Pdps = _CGgsnTotalRejectedIpv6Pdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 32),
    _CGgsnTotalRejectedIpv6Pdps_Type()
)
cGgsnTotalRejectedIpv6Pdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnTotalRejectedIpv6Pdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnTotalRejectedIpv6Pdps.setUnits("PDPs")
if mibBuilder.loadTexts:
    cGgsnTotalRejectedIpv6Pdps.setDescription("This object represents the total number of rejected ipv6 PDP context activation requests. Trigger Condition: The counter is incremented when a ipv6 PDP activation request is rejected.")
_CGgsnSentIpv6SigMessages_Type = Counter32
_CGgsnSentIpv6SigMessages_Object = MibScalar
cGgsnSentIpv6SigMessages = _CGgsnSentIpv6SigMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 33),
    _CGgsnSentIpv6SigMessages_Type()
)
cGgsnSentIpv6SigMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSentIpv6SigMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSentIpv6SigMessages.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnSentIpv6SigMessages.setDescription("The total number of GTP signalling messages related to the IPv6 PDP sent by GGSN. Trigger Condition: The counter is incremented whenever a GTP signalling message for IPv6 PDP is sent out, including retries.")
_CGgsnReceivedIpv6SigMessages_Type = Counter32
_CGgsnReceivedIpv6SigMessages_Object = MibScalar
cGgsnReceivedIpv6SigMessages = _CGgsnReceivedIpv6SigMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 34),
    _CGgsnReceivedIpv6SigMessages_Type()
)
cGgsnReceivedIpv6SigMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnReceivedIpv6SigMessages.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnReceivedIpv6SigMessages.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnReceivedIpv6SigMessages.setDescription("The total number of GTP signalling messages related to the IPv6 PDP received by GGSN. Trigger Condition: The counter is incremented whenever a GTP signalling message for IPv6 PDP is received.")
_CGgsnSentIpv6PDUs_Type = Counter32
_CGgsnSentIpv6PDUs_Object = MibScalar
cGgsnSentIpv6PDUs = _CGgsnSentIpv6PDUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 35),
    _CGgsnSentIpv6PDUs_Type()
)
cGgsnSentIpv6PDUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSentIpv6PDUs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSentIpv6PDUs.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnSentIpv6PDUs.setDescription("The number of ipv6 data packets sent by GGSN. Trigger Condition: The counter is incremented whenever a G-PDU is sent out by the GGSN.")
_CGgsnReceivedIpv6PDUs_Type = Counter32
_CGgsnReceivedIpv6PDUs_Object = MibScalar
cGgsnReceivedIpv6PDUs = _CGgsnReceivedIpv6PDUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 36),
    _CGgsnReceivedIpv6PDUs_Type()
)
cGgsnReceivedIpv6PDUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnReceivedIpv6PDUs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnReceivedIpv6PDUs.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnReceivedIpv6PDUs.setDescription("The number of ipv6 data packets receivd by GGSN. Trigger Condition: This counter is incremented for each G-PDU received.")
_CGgsnSentIpv6PDUOctets_Type = Counter64
_CGgsnSentIpv6PDUOctets_Object = MibScalar
cGgsnSentIpv6PDUOctets = _CGgsnSentIpv6PDUOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 37),
    _CGgsnSentIpv6PDUOctets_Type()
)
cGgsnSentIpv6PDUOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnSentIpv6PDUOctets.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSentIpv6PDUOctets.setUnits("bytes")
if mibBuilder.loadTexts:
    cGgsnSentIpv6PDUOctets.setDescription("The number of ipv6 data bytes sent, in PDU messages, by GGSN. Trigger Condition: The counter is incremented whenever a G-PDU is sent out by the GGSN.")
_CGgsnReceivedIpv6PDUOctets_Type = Counter64
_CGgsnReceivedIpv6PDUOctets_Object = MibScalar
cGgsnReceivedIpv6PDUOctets = _CGgsnReceivedIpv6PDUOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 38),
    _CGgsnReceivedIpv6PDUOctets_Type()
)
cGgsnReceivedIpv6PDUOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnReceivedIpv6PDUOctets.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnReceivedIpv6PDUOctets.setUnits("bytes")
if mibBuilder.loadTexts:
    cGgsnReceivedIpv6PDUOctets.setDescription("The number of ipv6 data bytes received, in PDU messages, by GGSN. Trigger Condition: The counter is incremented for each G-PDU received.")
_CGgsnVersionNotSupportedMsgs_Type = Counter32
_CGgsnVersionNotSupportedMsgs_Object = MibScalar
cGgsnVersionNotSupportedMsgs = _CGgsnVersionNotSupportedMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 39),
    _CGgsnVersionNotSupportedMsgs_Type()
)
cGgsnVersionNotSupportedMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnVersionNotSupportedMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnVersionNotSupportedMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnVersionNotSupportedMsgs.setDescription("The number of GTP messages received from devices running an unsupported version of the GTP.")
_CGgsnUnkownGtpMsgs_Type = Counter32
_CGgsnUnkownGtpMsgs_Object = MibScalar
cGgsnUnkownGtpMsgs = _CGgsnUnkownGtpMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 40),
    _CGgsnUnkownGtpMsgs_Type()
)
cGgsnUnkownGtpMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnUnkownGtpMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnUnkownGtpMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnUnkownGtpMsgs.setDescription("The number of unknown GTP messages received.")
_CGgsnTooShortMsgs_Type = Counter32
_CGgsnTooShortMsgs_Object = MibScalar
cGgsnTooShortMsgs = _CGgsnTooShortMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 41),
    _CGgsnTooShortMsgs_Type()
)
cGgsnTooShortMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnTooShortMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnTooShortMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnTooShortMsgs.setDescription("The number of GTP messages received that are too short to hold the GTP header for the supported GTP version.")
_CGgsnMandIeMissingMsgs_Type = Counter32
_CGgsnMandIeMissingMsgs_Object = MibScalar
cGgsnMandIeMissingMsgs = _CGgsnMandIeMissingMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 42),
    _CGgsnMandIeMissingMsgs_Type()
)
cGgsnMandIeMissingMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnMandIeMissingMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnMandIeMissingMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnMandIeMissingMsgs.setDescription("The number of GTP messages received with a missing mandatory information element.")
_CGgsnMandIeIncorrectMsgs_Type = Counter32
_CGgsnMandIeIncorrectMsgs_Object = MibScalar
cGgsnMandIeIncorrectMsgs = _CGgsnMandIeIncorrectMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 43),
    _CGgsnMandIeIncorrectMsgs_Type()
)
cGgsnMandIeIncorrectMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnMandIeIncorrectMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnMandIeIncorrectMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnMandIeIncorrectMsgs.setDescription("The number of GTP messages received with an incorrect mandatory information element, for example, with an information element that has an incorrect length.")
_CGgsnOptIeInvalidMsgs_Type = Counter32
_CGgsnOptIeInvalidMsgs_Object = MibScalar
cGgsnOptIeInvalidMsgs = _CGgsnOptIeInvalidMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 44),
    _CGgsnOptIeInvalidMsgs_Type()
)
cGgsnOptIeInvalidMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnOptIeInvalidMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnOptIeInvalidMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnOptIeInvalidMsgs.setDescription("The number of GTP messages received with an information element that contains a value that is not within the defined range for that IE. GTP messages with invalid optional IEs are processed as if the IE was not present.")
_CGgsnIeUnknownMsgs_Type = Counter32
_CGgsnIeUnknownMsgs_Object = MibScalar
cGgsnIeUnknownMsgs = _CGgsnIeUnknownMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 45),
    _CGgsnIeUnknownMsgs_Type()
)
cGgsnIeUnknownMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnIeUnknownMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnIeUnknownMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnIeUnknownMsgs.setDescription("The number of GTP messages received with an information element of an unknown type.")
_CGgsnIeOutOfOrderMsgs_Type = Counter32
_CGgsnIeOutOfOrderMsgs_Object = MibScalar
cGgsnIeOutOfOrderMsgs = _CGgsnIeOutOfOrderMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 46),
    _CGgsnIeOutOfOrderMsgs_Type()
)
cGgsnIeOutOfOrderMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnIeOutOfOrderMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnIeOutOfOrderMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnIeOutOfOrderMsgs.setDescription("The number of GTP messages received with an information element out of order.")
_CGgsnIeUnexpectedMsgs_Type = Counter32
_CGgsnIeUnexpectedMsgs_Object = MibScalar
cGgsnIeUnexpectedMsgs = _CGgsnIeUnexpectedMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 47),
    _CGgsnIeUnexpectedMsgs_Type()
)
cGgsnIeUnexpectedMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnIeUnexpectedMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnIeUnexpectedMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnIeUnexpectedMsgs.setDescription("The number of GTP messages received with an information element that is not expected in the GTP message, but is defined in GTP. GTP messages with unexpected IEs are processed as if the IE was not present.")
_CGgsnIeDuplicatedMsgs_Type = Counter32
_CGgsnIeDuplicatedMsgs_Object = MibScalar
cGgsnIeDuplicatedMsgs = _CGgsnIeDuplicatedMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 48),
    _CGgsnIeDuplicatedMsgs_Type()
)
cGgsnIeDuplicatedMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnIeDuplicatedMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnIeDuplicatedMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnIeDuplicatedMsgs.setDescription("The number of GTP messages received with a duplicated information element.")
_CGgsnOptIeIncorrectMsgs_Type = Counter32
_CGgsnOptIeIncorrectMsgs_Object = MibScalar
cGgsnOptIeIncorrectMsgs = _CGgsnOptIeIncorrectMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 49),
    _CGgsnOptIeIncorrectMsgs_Type()
)
cGgsnOptIeIncorrectMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnOptIeIncorrectMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnOptIeIncorrectMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnOptIeIncorrectMsgs.setDescription("The number of GTP messages received with an optional IE that is incorrect, which prevents the GGSN from processing the GTP message correctly.")
_CGgsnPdpWithoutTftExistsPdps_Type = Counter32
_CGgsnPdpWithoutTftExistsPdps_Object = MibScalar
cGgsnPdpWithoutTftExistsPdps = _CGgsnPdpWithoutTftExistsPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 1, 50),
    _CGgsnPdpWithoutTftExistsPdps_Type()
)
cGgsnPdpWithoutTftExistsPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnPdpWithoutTftExistsPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPdpWithoutTftExistsPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnPdpWithoutTftExistsPdps.setDescription("The number of create PDP context requests received without traffic flow template information element.")
_CGgsnNotifMgmt_ObjectIdentity = ObjectIdentity
cGgsnNotifMgmt = _CGgsnNotifMgmt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2)
)


class _CGgsnNotifEnabled_Type(TruthValue):
    """Custom type cGgsnNotifEnabled based on TruthValue"""
    defaultValue = 2


_CGgsnNotifEnabled_Type.__name__ = "TruthValue"
_CGgsnNotifEnabled_Object = MibScalar
cGgsnNotifEnabled = _CGgsnNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 1),
    _CGgsnNotifEnabled_Type()
)
cGgsnNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnNotifEnabled.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnNotifEnabled.setDescription("Indicates whether cGgsnNotification notification will be sent when a notification is generated by the device. - 'true', it will enable the device to send a notification, as well as logging the notification to the cGgsnHistNotifTable. - 'false', it will prevent the device from sending out a notification, but it will still log the notification into cGgsnHistNotifTable.")


class _CGgsnNotifLeastSeverLevel_Type(CiscoAlarmSeverity):
    """Custom type cGgsnNotifLeastSeverLevel based on CiscoAlarmSeverity"""
    defaultValue = 7


_CGgsnNotifLeastSeverLevel_Type.__name__ = "CiscoAlarmSeverity"
_CGgsnNotifLeastSeverLevel_Object = MibScalar
cGgsnNotifLeastSeverLevel = _CGgsnNotifLeastSeverLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 2),
    _CGgsnNotifLeastSeverLevel_Type()
)
cGgsnNotifLeastSeverLevel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnNotifLeastSeverLevel.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnNotifLeastSeverLevel.setDescription("Indicates the least severity level of the cGgsnNotification notifications to be generated by the device. Thus, notifications are not generated for alarms with a severity level less urgent than the value of this object. This object cannot be set to cleared(1) or indeterminate(2).")
_CGgsnGeneratedNotifs_Type = Counter32
_CGgsnGeneratedNotifs_Object = MibScalar
cGgsnGeneratedNotifs = _CGgsnGeneratedNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 3),
    _CGgsnGeneratedNotifs_Type()
)
cGgsnGeneratedNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnGeneratedNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnGeneratedNotifs.setUnits("notifications")
if mibBuilder.loadTexts:
    cGgsnGeneratedNotifs.setDescription("The number of cGgsnNotification notifications that have been generated since sysUpTime.")
_CGgsnIgnoredAlarms_Type = Counter32
_CGgsnIgnoredAlarms_Object = MibScalar
cGgsnIgnoredAlarms = _CGgsnIgnoredAlarms_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 4),
    _CGgsnIgnoredAlarms_Type()
)
cGgsnIgnoredAlarms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnIgnoredAlarms.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnIgnoredAlarms.setUnits("notifications")
if mibBuilder.loadTexts:
    cGgsnIgnoredAlarms.setDescription("The number of alarms which are less severe than cGgsnNotifLeastSeverLevel since sysUpTime, and thus, for which no notification was generated.")


class _CGgsnHistNotifMaxLength_Type(Integer32):
    """Custom type cGgsnHistNotifMaxLength based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CGgsnHistNotifMaxLength_Type.__name__ = "Integer32"
_CGgsnHistNotifMaxLength_Object = MibScalar
cGgsnHistNotifMaxLength = _CGgsnHistNotifMaxLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 5),
    _CGgsnHistNotifMaxLength_Type()
)
cGgsnHistNotifMaxLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnHistNotifMaxLength.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHistNotifMaxLength.setUnits("entries")
if mibBuilder.loadTexts:
    cGgsnHistNotifMaxLength.setDescription("The maximum number of entries to be retained in the cGgsnHistNotifTable. When the table is full, the oldest entries are removed to make space for new entries.")


class _CGgsnHistNotifLatestIndex_Type(Unsigned32):
    """Custom type cGgsnHistNotifLatestIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CGgsnHistNotifLatestIndex_Type.__name__ = "Unsigned32"
_CGgsnHistNotifLatestIndex_Object = MibScalar
cGgsnHistNotifLatestIndex = _CGgsnHistNotifLatestIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 6),
    _CGgsnHistNotifLatestIndex_Type()
)
cGgsnHistNotifLatestIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnHistNotifLatestIndex.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHistNotifLatestIndex.setDescription("The value of cGgsnHistNotifIndex for the most recently created entry in cGgsnHistNotifTable.")
_CGgsnHistNotifTable_Object = MibTable
cGgsnHistNotifTable = _CGgsnHistNotifTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 7)
)
if mibBuilder.loadTexts:
    cGgsnHistNotifTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHistNotifTable.setDescription("A history table of the most recent cGgsnNotification notifications generated by this device. If a new cGgsnNotification notification is generated when the number of entries is equal to cGgsnHistNotifMaxLength, then the oldest entry is deleted and replaced with an entry for the latest notification.")
_CGgsnHistNotifEntry_Object = MibTableRow
cGgsnHistNotifEntry = _CGgsnHistNotifEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 7, 1)
)
cGgsnHistNotifEntry.setIndexNames(
    (0, "CISCO-GGSN-MIB", "cGgsnHistNotifIndex"),
)
if mibBuilder.loadTexts:
    cGgsnHistNotifEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHistNotifEntry.setDescription("Detailed information concerning a particular notification that previously generated from this device.")


class _CGgsnHistNotifIndex_Type(Unsigned32):
    """Custom type cGgsnHistNotifIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CGgsnHistNotifIndex_Type.__name__ = "Unsigned32"
_CGgsnHistNotifIndex_Object = MibTableColumn
cGgsnHistNotifIndex = _CGgsnHistNotifIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 7, 1, 1),
    _CGgsnHistNotifIndex_Type()
)
cGgsnHistNotifIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnHistNotifIndex.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHistNotifIndex.setDescription("A monotonically increasing integer for the sole purpose of indexing notifications. When it reaches the maximum value, it wraps the value back to 1.")


class _CGgsnHistNotifType_Type(Integer32):
    """Custom type cGgsnHistNotifType based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("ggsnServiceUp", 1),
          ("ggsnServiceDown", 2),
          ("mapSgsnUp", 3),
          ("mapSgsnDown", 4),
          ("noResource", 5),
          ("noRADIUS", 6),
          ("noDHCPServer", 7),
          ("ipAllocationFail", 8),
          ("authenticationFail", 9),
          ("apnUnreachable", 10))
    )


_CGgsnHistNotifType_Type.__name__ = "Integer32"
_CGgsnHistNotifType_Object = MibTableColumn
cGgsnHistNotifType = _CGgsnHistNotifType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 7, 1, 2),
    _CGgsnHistNotifType_Type()
)
cGgsnHistNotifType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnHistNotifType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHistNotifType.setDescription("This object indicates the type of notification.")
_CGgsnHistNotifSeverity_Type = CiscoAlarmSeverity
_CGgsnHistNotifSeverity_Object = MibTableColumn
cGgsnHistNotifSeverity = _CGgsnHistNotifSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 7, 1, 3),
    _CGgsnHistNotifSeverity_Type()
)
cGgsnHistNotifSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnHistNotifSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHistNotifSeverity.setDescription("This object indicates the severity level of the notification. This object cannot be set to cleared(1) or indeterminate(2).")
_CGgsnHistNotifTimestamp_Type = TimeStamp
_CGgsnHistNotifTimestamp_Object = MibTableColumn
cGgsnHistNotifTimestamp = _CGgsnHistNotifTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 7, 1, 4),
    _CGgsnHistNotifTimestamp_Type()
)
cGgsnHistNotifTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnHistNotifTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHistNotifTimestamp.setDescription("This object indicates the value of sysUpTime when this notification was generated.")
_CGgsnHistNotifGgsnIpAddrType_Type = InetAddressType
_CGgsnHistNotifGgsnIpAddrType_Object = MibTableColumn
cGgsnHistNotifGgsnIpAddrType = _CGgsnHistNotifGgsnIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 7, 1, 5),
    _CGgsnHistNotifGgsnIpAddrType_Type()
)
cGgsnHistNotifGgsnIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnHistNotifGgsnIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHistNotifGgsnIpAddrType.setDescription("This object indicates the type of Internet address by which cGgsnHistNotifGgsnIpAddr is reachable.")
_CGgsnHistNotifGgsnIpAddr_Type = InetAddress
_CGgsnHistNotifGgsnIpAddr_Object = MibTableColumn
cGgsnHistNotifGgsnIpAddr = _CGgsnHistNotifGgsnIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 7, 1, 6),
    _CGgsnHistNotifGgsnIpAddr_Type()
)
cGgsnHistNotifGgsnIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnHistNotifGgsnIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHistNotifGgsnIpAddr.setDescription("The object indicates the IP address that uniquely identifies the device which generated the notification.")


class _CGgsnHistNotifInfo_Type(DisplayString):
    """Custom type cGgsnHistNotifInfo based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CGgsnHistNotifInfo_Type.__name__ = "DisplayString"
_CGgsnHistNotifInfo_Object = MibTableColumn
cGgsnHistNotifInfo = _CGgsnHistNotifInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 7, 1, 7),
    _CGgsnHistNotifInfo_Type()
)
cGgsnHistNotifInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnHistNotifInfo.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnHistNotifInfo.setDescription("A textual description of cGgsnHistNotifType, which potentially contains additional information (more than just the type of alarm). If the text of the message exceeds 64 bytes, the message will be truncated to 63 bytes and a '*' character will be appended to indicate the message has been truncated.")


class _CGgsnServiceNotifEnabled_Type(TruthValue):
    """Custom type cGgsnServiceNotifEnabled based on TruthValue"""
    defaultValue = 2


_CGgsnServiceNotifEnabled_Type.__name__ = "TruthValue"
_CGgsnServiceNotifEnabled_Object = MibScalar
cGgsnServiceNotifEnabled = _CGgsnServiceNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 8),
    _CGgsnServiceNotifEnabled_Type()
)
cGgsnServiceNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnServiceNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnServiceNotifEnabled.setDescription("Indicates whether cGgsnInServiceNotif notification and cGgsnMaintenanceNotif notification will be sent when a notification is generated by the device. - 'true', it will enable the device to send a notification. - 'false', it will prevent the device from sending out a notification.")


class _CGgsnMemoryNotifEnabled_Type(TruthValue):
    """Custom type cGgsnMemoryNotifEnabled based on TruthValue"""
    defaultValue = 2


_CGgsnMemoryNotifEnabled_Type.__name__ = "TruthValue"
_CGgsnMemoryNotifEnabled_Object = MibScalar
cGgsnMemoryNotifEnabled = _CGgsnMemoryNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 9),
    _CGgsnMemoryNotifEnabled_Type()
)
cGgsnMemoryNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnMemoryNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnMemoryNotifEnabled.setDescription("Indicates whether cGgsnMemThresholdReachedNotif notification and cGgsnMemThresholdClearedNotif notification will be sent when a notification is generated by the device. - 'true', it will enable the device to send a notification. - 'false', it will prevent the device from sending out a notification.")


class _CGgsnPdfNotifEnabled_Type(TruthValue):
    """Custom type cGgsnPdfNotifEnabled based on TruthValue"""
    defaultValue = 2


_CGgsnPdfNotifEnabled_Type.__name__ = "TruthValue"
_CGgsnPdfNotifEnabled_Object = MibScalar
cGgsnPdfNotifEnabled = _CGgsnPdfNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 10),
    _CGgsnPdfNotifEnabled_Type()
)
cGgsnPdfNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnPdfNotifEnabled.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfNotifEnabled.setDescription("Indicates whether cGgsnPdfStateUpNotif notification and cGgsnPdfStateDownNotiff notification will be sent when a notification is generated by the device. - 'true', it will enable the device to send a notification. - 'false', it will prevent the device from sending out a notification.")


class _CGgsnGlobalErrorNotifEnabled_Type(TruthValue):
    """Custom type cGgsnGlobalErrorNotifEnabled based on TruthValue"""
    defaultValue = 2


_CGgsnGlobalErrorNotifEnabled_Type.__name__ = "TruthValue"
_CGgsnGlobalErrorNotifEnabled_Object = MibScalar
cGgsnGlobalErrorNotifEnabled = _CGgsnGlobalErrorNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 11),
    _CGgsnGlobalErrorNotifEnabled_Type()
)
cGgsnGlobalErrorNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnGlobalErrorNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnGlobalErrorNotifEnabled.setDescription("Indicates whether cGgsnGlobalErrorNotif notification will be sent when a notification is generated by the device. - 'true', it will enable the device to send a notification. - 'false', it will prevent the device from sending out a notification.")


class _CGgsnAccessPointNotifEnabled_Type(TruthValue):
    """Custom type cGgsnAccessPointNotifEnabled based on TruthValue"""
    defaultValue = 2


_CGgsnAccessPointNotifEnabled_Type.__name__ = "TruthValue"
_CGgsnAccessPointNotifEnabled_Object = MibScalar
cGgsnAccessPointNotifEnabled = _CGgsnAccessPointNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 12),
    _CGgsnAccessPointNotifEnabled_Type()
)
cGgsnAccessPointNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnAccessPointNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnAccessPointNotifEnabled.setDescription("Indicates whether cGgsnAccessPointNameNotif notification will be sent when a notification is generated by the device. - 'true', it will enable the device to send a notification. - 'false', it will prevent the device from sending out a notification.")


class _CGgsnPdpNotifEnabled_Type(TruthValue):
    """Custom type cGgsnPdpNotifEnabled based on TruthValue"""
    defaultValue = 2


_CGgsnPdpNotifEnabled_Type.__name__ = "TruthValue"
_CGgsnPdpNotifEnabled_Object = MibScalar
cGgsnPdpNotifEnabled = _CGgsnPdpNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 2, 13),
    _CGgsnPdpNotifEnabled_Type()
)
cGgsnPdpNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnPdpNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPdpNotifEnabled.setDescription("Indicates whether cGgsnPacketDataProtocolNotif notification will be sent when a notification is generated by the device. - 'true', it will enable the device to send a notification. - 'false', it will prevent the device from sending out a notification.")
_CGgsnConfigurations_ObjectIdentity = ObjectIdentity
cGgsnConfigurations = _CGgsnConfigurations_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3)
)


class _CGgsnDefaultIpAllocationMethod_Type(Integer32):
    """Custom type cGgsnDefaultIpAllocationMethod based on Integer32"""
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
        *(("disable", 1),
          ("dhcp", 2),
          ("radius", 3))
    )


_CGgsnDefaultIpAllocationMethod_Type.__name__ = "Integer32"
_CGgsnDefaultIpAllocationMethod_Object = MibScalar
cGgsnDefaultIpAllocationMethod = _CGgsnDefaultIpAllocationMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 1),
    _CGgsnDefaultIpAllocationMethod_Type()
)
cGgsnDefaultIpAllocationMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnDefaultIpAllocationMethod.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnDefaultIpAllocationMethod.setDescription("Specifies the default method by which the GGSN obtains address leases for mobile user sessions. - 'disable', which indicates that dynamic address allocation is disabled. - 'dhcp', which indicates that the DHCP server will be used. - 'radius', which indicates that the radius server will be used.")


class _CGgsnIdlePdpPurgeTimer_Type(Unsigned32):
    """Custom type cGgsnIdlePdpPurgeTimer based on Unsigned32"""
    defaultValue = 72

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CGgsnIdlePdpPurgeTimer_Type.__name__ = "Unsigned32"
_CGgsnIdlePdpPurgeTimer_Object = MibScalar
cGgsnIdlePdpPurgeTimer = _CGgsnIdlePdpPurgeTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 2),
    _CGgsnIdlePdpPurgeTimer_Type()
)
cGgsnIdlePdpPurgeTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnIdlePdpPurgeTimer.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnIdlePdpPurgeTimer.setUnits("hours")
if mibBuilder.loadTexts:
    cGgsnIdlePdpPurgeTimer.setDescription("This object specifies the time that the GGSN waits before purging idle PDP contexts. A value '0' will disable the purge timer.")
_CGgsnIpDupProtectTable_Object = MibTable
cGgsnIpDupProtectTable = _CGgsnIpDupProtectTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cGgsnIpDupProtectTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnIpDupProtectTable.setDescription("This table contains the range of IP address used in the GPRS PLMN. These IP addresses are used to avoid IP address duplication in GPRS network. IP address duplication occurs when a MS uses an IP address which is already used in the PLMN. The IP addresses configured inside GPRS network should be in these ranges and MS IP address should not be in this range.")
_CGgsnIpDupProtectEntry_Object = MibTableRow
cGgsnIpDupProtectEntry = _CGgsnIpDupProtectEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 3, 1)
)
cGgsnIpDupProtectEntry.setIndexNames(
    (0, "CISCO-GGSN-MIB", "cGgsnMsExcludeRangeStartIpType"),
    (0, "CISCO-GGSN-MIB", "cGgsnMsExcludeRangeStartIp"),
    (0, "CISCO-GGSN-MIB", "cGgsnMsExcludeRangeEndIpType"),
    (0, "CISCO-GGSN-MIB", "cGgsnMsExcludeRangeEndIp"),
)
if mibBuilder.loadTexts:
    cGgsnIpDupProtectEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnIpDupProtectEntry.setDescription("Entry containing the start and end IP address in the address range. An Entry with start IP > end IP is not allowed. No new entry will be accepted if that would cause any IP address(es) to be represented by more than one row in this table.")
_CGgsnMsExcludeRangeStartIpType_Type = InetAddressType
_CGgsnMsExcludeRangeStartIpType_Object = MibTableColumn
cGgsnMsExcludeRangeStartIpType = _CGgsnMsExcludeRangeStartIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 3, 1, 1),
    _CGgsnMsExcludeRangeStartIpType_Type()
)
cGgsnMsExcludeRangeStartIpType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnMsExcludeRangeStartIpType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnMsExcludeRangeStartIpType.setDescription("The type of Internet address by which cGgsnMsExcludeRangeStartIp is reachable. The value of this object should be same as cGgsnMsExcludeRangeEndIpType.")


class _CGgsnMsExcludeRangeStartIp_Type(InetAddress):
    """Custom type cGgsnMsExcludeRangeStartIp based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 20),
    )


_CGgsnMsExcludeRangeStartIp_Type.__name__ = "InetAddress"
_CGgsnMsExcludeRangeStartIp_Object = MibTableColumn
cGgsnMsExcludeRangeStartIp = _CGgsnMsExcludeRangeStartIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 3, 1, 2),
    _CGgsnMsExcludeRangeStartIp_Type()
)
cGgsnMsExcludeRangeStartIp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnMsExcludeRangeStartIp.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnMsExcludeRangeStartIp.setDescription("Starting IP address in the address range.")
_CGgsnMsExcludeRangeEndIpType_Type = InetAddressType
_CGgsnMsExcludeRangeEndIpType_Object = MibTableColumn
cGgsnMsExcludeRangeEndIpType = _CGgsnMsExcludeRangeEndIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 3, 1, 3),
    _CGgsnMsExcludeRangeEndIpType_Type()
)
cGgsnMsExcludeRangeEndIpType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnMsExcludeRangeEndIpType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnMsExcludeRangeEndIpType.setDescription("The type of Internet address by which cGgsnMsExcludeRangeEndIp is reachable. The value of this object should be same as cGgsnMsExcludeRangeStartIpType.")


class _CGgsnMsExcludeRangeEndIp_Type(InetAddress):
    """Custom type cGgsnMsExcludeRangeEndIp based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 20),
    )


_CGgsnMsExcludeRangeEndIp_Type.__name__ = "InetAddress"
_CGgsnMsExcludeRangeEndIp_Object = MibTableColumn
cGgsnMsExcludeRangeEndIp = _CGgsnMsExcludeRangeEndIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 3, 1, 4),
    _CGgsnMsExcludeRangeEndIp_Type()
)
cGgsnMsExcludeRangeEndIp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnMsExcludeRangeEndIp.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnMsExcludeRangeEndIp.setDescription("Ending IP address in the address range.")
_CGgsnIpDupProtectRowStatus_Type = RowStatus
_CGgsnIpDupProtectRowStatus_Object = MibTableColumn
cGgsnIpDupProtectRowStatus = _CGgsnIpDupProtectRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 3, 1, 5),
    _CGgsnIpDupProtectRowStatus_Type()
)
cGgsnIpDupProtectRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnIpDupProtectRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnIpDupProtectRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo' and the objects cGgsnMsExcludeRangeStartIpv6Prefixlen and cGgsnMsExcludeRangeEndIpv6Prefixlen should be set to valid values. To delete a row, set this object to 'destroy'.")
_CGgsnMsExcludeRangeStartIpv6Prefixlen_Type = InetAddressPrefixLength
_CGgsnMsExcludeRangeStartIpv6Prefixlen_Object = MibTableColumn
cGgsnMsExcludeRangeStartIpv6Prefixlen = _CGgsnMsExcludeRangeStartIpv6Prefixlen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 3, 1, 6),
    _CGgsnMsExcludeRangeStartIpv6Prefixlen_Type()
)
cGgsnMsExcludeRangeStartIpv6Prefixlen.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnMsExcludeRangeStartIpv6Prefixlen.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnMsExcludeRangeStartIpv6Prefixlen.setDescription("This object represents the IPv6 prefix length supplied for the cGgsnMsExcludeRangeStartIp.The value of this object will be zero when cGgsnMsExcludeRangeStartIpType is IPv4.")
_CGgsnMsExcludeRangeEndIpv6Prefixlen_Type = InetAddressPrefixLength
_CGgsnMsExcludeRangeEndIpv6Prefixlen_Object = MibTableColumn
cGgsnMsExcludeRangeEndIpv6Prefixlen = _CGgsnMsExcludeRangeEndIpv6Prefixlen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 3, 1, 7),
    _CGgsnMsExcludeRangeEndIpv6Prefixlen_Type()
)
cGgsnMsExcludeRangeEndIpv6Prefixlen.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnMsExcludeRangeEndIpv6Prefixlen.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnMsExcludeRangeEndIpv6Prefixlen.setDescription("This object represents the IPv6 prefix length supplied for the cGgsnMsExcludeRangeEndIp.The value of this object will be zero when cGgsnMsExcludeRangeEndIpType is IPv4.")
_CGgsnDefaultAggregTable_Object = MibTable
cGgsnDefaultAggregTable = _CGgsnDefaultAggregTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cGgsnDefaultAggregTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnDefaultAggregTable.setDescription("This table contains the list of default aggregate routes configured on the GGSN. GGSN uses a static host route to forward user data packets for each PDP context received from Gi interface to Gn interface. Using the aggregate route (address range), the total number of static routes implemented in the GGSN for PDP requests can be greatly reduced.")
_CGgsnDefaultAggregEntry_Object = MibTableRow
cGgsnDefaultAggregEntry = _CGgsnDefaultAggregEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 4, 1)
)
cGgsnDefaultAggregEntry.setIndexNames(
    (0, "CISCO-GGSN-MIB", "cGgsnDefaultAggregIpAddrType"),
    (0, "CISCO-GGSN-MIB", "cGgsnDefaultAggregIpAddr"),
    (0, "CISCO-GGSN-MIB", "cGgsnDefaultAggregIpMask"),
)
if mibBuilder.loadTexts:
    cGgsnDefaultAggregEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnDefaultAggregEntry.setDescription("An Entry contains the IP network prefix which is used to combine the routes of PDP requests for the same network as a single route on the GGSN.")
_CGgsnDefaultAggregIpAddrType_Type = InetAddressType
_CGgsnDefaultAggregIpAddrType_Object = MibTableColumn
cGgsnDefaultAggregIpAddrType = _CGgsnDefaultAggregIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 4, 1, 1),
    _CGgsnDefaultAggregIpAddrType_Type()
)
cGgsnDefaultAggregIpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnDefaultAggregIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnDefaultAggregIpAddrType.setDescription("This object specifies the type of Internet address denoted by cGgsnDefaultAggregIpAddr.")


class _CGgsnDefaultAggregIpAddr_Type(InetAddress):
    """Custom type cGgsnDefaultAggregIpAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 20),
    )


_CGgsnDefaultAggregIpAddr_Type.__name__ = "InetAddress"
_CGgsnDefaultAggregIpAddr_Object = MibTableColumn
cGgsnDefaultAggregIpAddr = _CGgsnDefaultAggregIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 4, 1, 2),
    _CGgsnDefaultAggregIpAddr_Type()
)
cGgsnDefaultAggregIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnDefaultAggregIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnDefaultAggregIpAddr.setDescription("This object specifies the IP address whose network prefix is going to be defined by cGgsnDefaultAggregIpMask.")
_CGgsnDefaultAggregIpMask_Type = CiscoInetAddressMask
_CGgsnDefaultAggregIpMask_Object = MibTableColumn
cGgsnDefaultAggregIpMask = _CGgsnDefaultAggregIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 4, 1, 3),
    _CGgsnDefaultAggregIpMask_Type()
)
cGgsnDefaultAggregIpMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnDefaultAggregIpMask.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnDefaultAggregIpMask.setDescription("This object specifies the net-mask pertaining to cGgsnDefaultAggregIpAddr.")
_CGgsnDefaultAggregRowStatus_Type = RowStatus
_CGgsnDefaultAggregRowStatus_Object = MibTableColumn
cGgsnDefaultAggregRowStatus = _CGgsnDefaultAggregRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 4, 1, 4),
    _CGgsnDefaultAggregRowStatus_Type()
)
cGgsnDefaultAggregRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnDefaultAggregRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnDefaultAggregRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo'. To delete a row, set this object to 'destroy'. The values 'createAndWait' and 'notInService' are not supported.")
_CGgsnDefaultAaaAuthServerGroup_Type = DisplayString
_CGgsnDefaultAaaAuthServerGroup_Object = MibScalar
cGgsnDefaultAaaAuthServerGroup = _CGgsnDefaultAaaAuthServerGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 5),
    _CGgsnDefaultAaaAuthServerGroup_Type()
)
cGgsnDefaultAaaAuthServerGroup.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnDefaultAaaAuthServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnDefaultAaaAuthServerGroup.setDescription("This object specifies the AAA radius server group that is used for authentication by all APN's on this GGSN.")
_CGgsnDefaultAaaAccServerGroup_Type = DisplayString
_CGgsnDefaultAaaAccServerGroup_Object = MibScalar
cGgsnDefaultAaaAccServerGroup = _CGgsnDefaultAaaAccServerGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 6),
    _CGgsnDefaultAaaAccServerGroup_Type()
)
cGgsnDefaultAaaAccServerGroup.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnDefaultAaaAccServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnDefaultAaaAccServerGroup.setDescription("This object specifies the AAA radius server group that is used for accounting by all APN's on this GGSN.")
_CGgsnPppVirtualTemplate_Type = InterfaceIndexOrZero
_CGgsnPppVirtualTemplate_Object = MibScalar
cGgsnPppVirtualTemplate = _CGgsnPppVirtualTemplate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 7),
    _CGgsnPppVirtualTemplate_Type()
)
cGgsnPppVirtualTemplate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnPppVirtualTemplate.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPppVirtualTemplate.setDescription("This object represents the virtual template interface used by PPP Type PDP's.")


class _CGgsnPppRegenVirtualTemplate_Type(InterfaceIndexOrZero):
    """Custom type cGgsnPppRegenVirtualTemplate based on InterfaceIndexOrZero"""
    defaultValue = 0


_CGgsnPppRegenVirtualTemplate_Type.__name__ = "InterfaceIndexOrZero"
_CGgsnPppRegenVirtualTemplate_Object = MibScalar
cGgsnPppRegenVirtualTemplate = _CGgsnPppRegenVirtualTemplate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 8),
    _CGgsnPppRegenVirtualTemplate_Type()
)
cGgsnPppRegenVirtualTemplate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnPppRegenVirtualTemplate.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPppRegenVirtualTemplate.setDescription("This object represents the virtual template interface used for PPP Regeneration by the APN's on which PPP Regeneration is configured. The value zero indicates that no interface is specified.")
_CGgsnPlmnIpAddrRangeTable_Object = MibTable
cGgsnPlmnIpAddrRangeTable = _CGgsnPlmnIpAddrRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 9)
)
if mibBuilder.loadTexts:
    cGgsnPlmnIpAddrRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnIpAddrRangeTable.setDescription("This table contains the range of IP addresses that belong to the PLMN nodes in a GPRS network. This range does not include address of various entities like RADIUS, DHCP, DNS servers, etc., which are not part of PLMN.")
_CGgsnPlmnIpAddrRangeEntry_Object = MibTableRow
cGgsnPlmnIpAddrRangeEntry = _CGgsnPlmnIpAddrRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 9, 1)
)
cGgsnPlmnIpAddrRangeEntry.setIndexNames(
    (0, "CISCO-GGSN-MIB", "cGgsnPlmnAddrRangeIpAddrType"),
    (0, "CISCO-GGSN-MIB", "cGgsnPlmnAddrRangeFirstIp"),
    (0, "CISCO-GGSN-MIB", "cGgsnPlmnAddrRangeLastIp"),
)
if mibBuilder.loadTexts:
    cGgsnPlmnIpAddrRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnIpAddrRangeEntry.setDescription("Entry containing the first and last IP address in the address range. An Entry with first-IP > last-IP is not allowed. No new entry will be accepted if that would cause any IP address(es) to be represented by more than one row in this table.")
_CGgsnPlmnAddrRangeIpAddrType_Type = InetAddressType
_CGgsnPlmnAddrRangeIpAddrType_Object = MibTableColumn
cGgsnPlmnAddrRangeIpAddrType = _CGgsnPlmnAddrRangeIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 9, 1, 1),
    _CGgsnPlmnAddrRangeIpAddrType_Type()
)
cGgsnPlmnAddrRangeIpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeIpAddrType.setDescription("The address type for cGgsnPlmnAddrRangeFirstIp and cGgsnPlmnAddrRangeLastIp addresses.")


class _CGgsnPlmnAddrRangeFirstIp_Type(InetAddress):
    """Custom type cGgsnPlmnAddrRangeFirstIp based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 20),
    )


_CGgsnPlmnAddrRangeFirstIp_Type.__name__ = "InetAddress"
_CGgsnPlmnAddrRangeFirstIp_Object = MibTableColumn
cGgsnPlmnAddrRangeFirstIp = _CGgsnPlmnAddrRangeFirstIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 9, 1, 2),
    _CGgsnPlmnAddrRangeFirstIp_Type()
)
cGgsnPlmnAddrRangeFirstIp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeFirstIp.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeFirstIp.setDescription("First IP address in the address range.")


class _CGgsnPlmnAddrRangeLastIp_Type(InetAddress):
    """Custom type cGgsnPlmnAddrRangeLastIp based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 20),
    )


_CGgsnPlmnAddrRangeLastIp_Type.__name__ = "InetAddress"
_CGgsnPlmnAddrRangeLastIp_Object = MibTableColumn
cGgsnPlmnAddrRangeLastIp = _CGgsnPlmnAddrRangeLastIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 9, 1, 3),
    _CGgsnPlmnAddrRangeLastIp_Type()
)
cGgsnPlmnAddrRangeLastIp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeLastIp.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeLastIp.setDescription("Last IP address in the address range.")
_CGgsnPlmnAddrRangeRowStatus_Type = RowStatus
_CGgsnPlmnAddrRangeRowStatus_Object = MibTableColumn
cGgsnPlmnAddrRangeRowStatus = _CGgsnPlmnAddrRangeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 9, 1, 4),
    _CGgsnPlmnAddrRangeRowStatus_Type()
)
cGgsnPlmnAddrRangeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo' and the objects cGgsnPlmnAddrRangeFirstIpv6Prefixlen and cGgsnPlmnAddrRangeLastIpv6Prefixlen should be set to valid values. To delete a row, set this object to 'destroy'. To modify a row, the row needs to be deleted and created fresh with new values.")


class _CGgsnPlmnAddrRangeUsage_Type(Integer32):
    """Custom type cGgsnPlmnAddrRangeUsage based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("security", 1),
          ("sgsn", 2))
    )


_CGgsnPlmnAddrRangeUsage_Type.__name__ = "Integer32"
_CGgsnPlmnAddrRangeUsage_Object = MibTableColumn
cGgsnPlmnAddrRangeUsage = _CGgsnPlmnAddrRangeUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 9, 1, 5),
    _CGgsnPlmnAddrRangeUsage_Type()
)
cGgsnPlmnAddrRangeUsage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeUsage.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeUsage.setDescription("This object specifies how the address range will be used by the GGSN. When set to 'security', the address range is used for GGSN security feature i.e. any TPDU with destination address that falls in this address range will be discarded. When set to 'sgsn', the address range denotes the sgsn address range in the local PLMN which can be used to check roaming MS.")
_CGgsnPlmnAddrRangeFirstIpv6Prefixlen_Type = InetAddressPrefixLength
_CGgsnPlmnAddrRangeFirstIpv6Prefixlen_Object = MibTableColumn
cGgsnPlmnAddrRangeFirstIpv6Prefixlen = _CGgsnPlmnAddrRangeFirstIpv6Prefixlen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 9, 1, 6),
    _CGgsnPlmnAddrRangeFirstIpv6Prefixlen_Type()
)
cGgsnPlmnAddrRangeFirstIpv6Prefixlen.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeFirstIpv6Prefixlen.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeFirstIpv6Prefixlen.setDescription("This object represents the IPv6 prefix length supplied for the cGgsnPlmnAddrRangeFirstIp .The value of this object will be zero when cGgsnPlmnAddrRangeFirstIpType is IPv4.")
_CGgsnPlmnAddrRangeLastIpv6Prefixlen_Type = InetAddressPrefixLength
_CGgsnPlmnAddrRangeLastIpv6Prefixlen_Object = MibTableColumn
cGgsnPlmnAddrRangeLastIpv6Prefixlen = _CGgsnPlmnAddrRangeLastIpv6Prefixlen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 9, 1, 7),
    _CGgsnPlmnAddrRangeLastIpv6Prefixlen_Type()
)
cGgsnPlmnAddrRangeLastIpv6Prefixlen.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeLastIpv6Prefixlen.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnAddrRangeLastIpv6Prefixlen.setDescription("This object represents the IPv6 prefix length supplied for the cGgsnPlmnAddrRangeLastIp .The value of this object will be zero when cGgsnPlmnAddrRangeLastIpType is IPv4.")
_CGgsnImsConfigurations_ObjectIdentity = ObjectIdentity
cGgsnImsConfigurations = _CGgsnImsConfigurations_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10)
)
_CGgsnPdfTable_Object = MibTable
cGgsnPdfTable = _CGgsnPdfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 1)
)
if mibBuilder.loadTexts:
    cGgsnPdfTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfTable.setDescription("This table contains the details of PDF server that the GGSN supports. The table elements describes their properties. PDF's are the server's to which the client GGSN makes the TCP connection using the COPS protocol over the Go interface. GGSN can have connections with multiple PDF's.")
_CGgsnPdfEntry_Object = MibTableRow
cGgsnPdfEntry = _CGgsnPdfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 1, 1)
)
cGgsnPdfEntry.setIndexNames(
    (0, "CISCO-GGSN-MIB", "cGgsnPdfGroupName"),
    (0, "CISCO-GGSN-MIB", "cGgsnPdfDomainName"),
    (0, "CISCO-GGSN-MIB", "cGgsnPdfIpAddressType"),
    (0, "CISCO-GGSN-MIB", "cGgsnPdfIpAddress"),
)
if mibBuilder.loadTexts:
    cGgsnPdfEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfEntry.setDescription("Entry containing the PDF servers details (name and IP address) and also how the GGSN should communicate with PDF, like timeout when there is no response, number of retries.")


class _CGgsnPdfGroupName_Type(SnmpAdminString):
    """Custom type cGgsnPdfGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CGgsnPdfGroupName_Type.__name__ = "SnmpAdminString"
_CGgsnPdfGroupName_Object = MibTableColumn
cGgsnPdfGroupName = _CGgsnPdfGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 1, 1, 1),
    _CGgsnPdfGroupName_Type()
)
cGgsnPdfGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnPdfGroupName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfGroupName.setDescription("This object specifies the PDF group name. Currently this group name is just an identity to this group.")


class _CGgsnPdfDomainName_Type(InetAddressDNS):
    """Custom type cGgsnPdfDomainName based on InetAddressDNS"""
    subtypeSpec = InetAddressDNS.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CGgsnPdfDomainName_Type.__name__ = "InetAddressDNS"
_CGgsnPdfDomainName_Object = MibTableColumn
cGgsnPdfDomainName = _CGgsnPdfDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 1, 1, 2),
    _CGgsnPdfDomainName_Type()
)
cGgsnPdfDomainName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnPdfDomainName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfDomainName.setDescription("This is a Fully Qualified Domain Name (FQDN), which has to be configured along with the IP address of the PDF. There will be no name resolving for the FQDN, it will be used as it is.")
_CGgsnPdfIpAddressType_Type = InetAddressType
_CGgsnPdfIpAddressType_Object = MibTableColumn
cGgsnPdfIpAddressType = _CGgsnPdfIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 1, 1, 3),
    _CGgsnPdfIpAddressType_Type()
)
cGgsnPdfIpAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnPdfIpAddressType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfIpAddressType.setDescription("This object specifies the type of IP address of the PDF server.")
_CGgsnPdfIpAddress_Type = InetAddress
_CGgsnPdfIpAddress_Object = MibTableColumn
cGgsnPdfIpAddress = _CGgsnPdfIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 1, 1, 4),
    _CGgsnPdfIpAddress_Type()
)
cGgsnPdfIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnPdfIpAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfIpAddress.setDescription("This object specifies the IP address of the PDF server. The type of the address is specified by the object cGgsnPdfIpAddressType.")
_CGgsnPdfRowStatus_Type = RowStatus
_CGgsnPdfRowStatus_Object = MibTableColumn
cGgsnPdfRowStatus = _CGgsnPdfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 1, 1, 5),
    _CGgsnPdfRowStatus_Type()
)
cGgsnPdfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPdfRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo(4)'. To delete a row, set this object to 'destroy(6)'.")


class _CGgsnPdfReconnectTimeOut_Type(Unsigned32):
    """Custom type cGgsnPdfReconnectTimeOut based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CGgsnPdfReconnectTimeOut_Type.__name__ = "Unsigned32"
_CGgsnPdfReconnectTimeOut_Object = MibTableColumn
cGgsnPdfReconnectTimeOut = _CGgsnPdfReconnectTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 1, 1, 6),
    _CGgsnPdfReconnectTimeOut_Type()
)
cGgsnPdfReconnectTimeOut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPdfReconnectTimeOut.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfReconnectTimeOut.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnPdfReconnectTimeOut.setDescription("Whenever a connection outage is detected (by keepalive mechanism etc.) by GGSN to the PDF server. The GGSN waits for the interval configured in this object. Once this timer is expired, another attempt is made for connection establishment.")


class _CGgsnPdfReconnectRetries_Type(Unsigned32):
    """Custom type cGgsnPdfReconnectRetries based on Unsigned32"""
    defaultValue = 65535

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
        ValueRangeConstraint(65535, 65535),
    )


_CGgsnPdfReconnectRetries_Type.__name__ = "Unsigned32"
_CGgsnPdfReconnectRetries_Object = MibTableColumn
cGgsnPdfReconnectRetries = _CGgsnPdfReconnectRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 1, 1, 7),
    _CGgsnPdfReconnectRetries_Type()
)
cGgsnPdfReconnectRetries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPdfReconnectRetries.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfReconnectRetries.setDescription("This is the number of attempts for connection establishment after the timeout value set in cGgsnPdfReconnectTimeOut. After the configured number of retries, all the COPS sessions (and associated PDP contexts) are cleared. The value '65535' which is default, will be infinite retries.")


class _CGgsnPdfReconExpPdpDelete_Type(TruthValue):
    """Custom type cGgsnPdfReconExpPdpDelete based on TruthValue"""
    defaultValue = 2


_CGgsnPdfReconExpPdpDelete_Type.__name__ = "TruthValue"
_CGgsnPdfReconExpPdpDelete_Object = MibTableColumn
cGgsnPdfReconExpPdpDelete = _CGgsnPdfReconExpPdpDelete_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 1, 1, 8),
    _CGgsnPdfReconExpPdpDelete_Type()
)
cGgsnPdfReconExpPdpDelete.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPdfReconExpPdpDelete.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfReconExpPdpDelete.setDescription("This objects defines the handling of the PDP context in the connection loss scenario. When this object is set to true, then on connection loss, the PDP delete will be initiated.")


class _CGgsnPdfReqRetryTimeOut_Type(Unsigned32):
    """Custom type cGgsnPdfReqRetryTimeOut based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CGgsnPdfReqRetryTimeOut_Type.__name__ = "Unsigned32"
_CGgsnPdfReqRetryTimeOut_Object = MibTableColumn
cGgsnPdfReqRetryTimeOut = _CGgsnPdfReqRetryTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 1, 1, 9),
    _CGgsnPdfReqRetryTimeOut_Type()
)
cGgsnPdfReqRetryTimeOut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPdfReqRetryTimeOut.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfReqRetryTimeOut.setUnits("seconds")
if mibBuilder.loadTexts:
    cGgsnPdfReqRetryTimeOut.setDescription("For each COPS REQ sent to PDF, GGSN will start a request retry timer with this value. If DEC is not received within the timeout, the REQ is resent for cGgsnPdfReqRetries times.")


class _CGgsnPdfReqRetries_Type(Unsigned32):
    """Custom type cGgsnPdfReqRetries based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CGgsnPdfReqRetries_Type.__name__ = "Unsigned32"
_CGgsnPdfReqRetries_Object = MibTableColumn
cGgsnPdfReqRetries = _CGgsnPdfReqRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 1, 1, 10),
    _CGgsnPdfReqRetries_Type()
)
cGgsnPdfReqRetries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPdfReqRetries.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfReqRetries.setDescription("This is the number of retries which has to be sent for the COPS REQ being sent. If DEC is not received even after sending the COPS REQ for configured number of retries, the PDP context activation/modification (which had triggered this REQ) is rejected.")
_CGgsnPcscfTable_Object = MibTable
cGgsnPcscfTable = _CGgsnPcscfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 2)
)
if mibBuilder.loadTexts:
    cGgsnPcscfTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPcscfTable.setDescription("This table contains the entries of P-CSCF groups with the addresses configured. One or more IP address can be configured per group name. This group in turn will be mapped to the APN. P-CSCF is a network element providing session management services. When the UE request the GGSN for P-CSCF address through activate PDP Request, these addresses will be returned to the UE in the order which they are configured.")
_CGgsnPcscfEntry_Object = MibTableRow
cGgsnPcscfEntry = _CGgsnPcscfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 2, 1)
)
cGgsnPcscfEntry.setIndexNames(
    (0, "CISCO-GGSN-MIB", "cGgsnPcscfGroupName"),
    (0, "CISCO-GGSN-MIB", "cGgsnPcscfIpAddressType"),
    (0, "CISCO-GGSN-MIB", "cGgsnPcscfIpAddress"),
)
if mibBuilder.loadTexts:
    cGgsnPcscfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPcscfEntry.setDescription("An entry is created when the user configures the group name and an IP address is set.")


class _CGgsnPcscfGroupName_Type(SnmpAdminString):
    """Custom type cGgsnPcscfGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CGgsnPcscfGroupName_Type.__name__ = "SnmpAdminString"
_CGgsnPcscfGroupName_Object = MibTableColumn
cGgsnPcscfGroupName = _CGgsnPcscfGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 2, 1, 1),
    _CGgsnPcscfGroupName_Type()
)
cGgsnPcscfGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnPcscfGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPcscfGroupName.setDescription("This group name is the identifier for the P-CSCF addresses configured.")
_CGgsnPcscfIpAddressType_Type = InetAddressType
_CGgsnPcscfIpAddressType_Object = MibTableColumn
cGgsnPcscfIpAddressType = _CGgsnPcscfIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 2, 1, 2),
    _CGgsnPcscfIpAddressType_Type()
)
cGgsnPcscfIpAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnPcscfIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPcscfIpAddressType.setDescription("This object specifies the type of the P-CSCF IP address.")
_CGgsnPcscfIpAddress_Type = InetAddress
_CGgsnPcscfIpAddress_Object = MibTableColumn
cGgsnPcscfIpAddress = _CGgsnPcscfIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 2, 1, 3),
    _CGgsnPcscfIpAddress_Type()
)
cGgsnPcscfIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnPcscfIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPcscfIpAddress.setDescription("This object specifies the IP address of the P-CSCF. The type of this address is specified by the object cGgsnPcscfIpAddressType.")
_CGgsnPcscfRowStatus_Type = RowStatus
_CGgsnPcscfRowStatus_Object = MibTableColumn
cGgsnPcscfRowStatus = _CGgsnPcscfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 10, 2, 1, 4),
    _CGgsnPcscfRowStatus_Type()
)
cGgsnPcscfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPcscfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPcscfRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo(4)'. To delete a row, set this object to 'destroy(6)'.")


class _CGgsnMemoryThreshold_Type(Unsigned32):
    """Custom type cGgsnMemoryThreshold based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_CGgsnMemoryThreshold_Type.__name__ = "Unsigned32"
_CGgsnMemoryThreshold_Object = MibScalar
cGgsnMemoryThreshold = _CGgsnMemoryThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 11),
    _CGgsnMemoryThreshold_Type()
)
cGgsnMemoryThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnMemoryThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnMemoryThreshold.setUnits("98304Bytes")
if mibBuilder.loadTexts:
    cGgsnMemoryThreshold.setDescription("GGSN memory overload protection is a mechanism to prevent GGSN from completely running out of memory when GGSN is running near its capacity or in some failure scenarios like CG down. A protection mechanism was put into place where charging triggers would be ignored, PDP create would be rejected, PDP update request will delete PDP, once the available memory on the GGSN drops below a configured threshold. Charging triggers occurs due to certain criteria's like volume limit, time limit. When one of the conditions is met , the CDR's are closed and will be updated to the charging gateway.")


class _CGgsnServiceMode_Type(Integer32):
    """Custom type cGgsnServiceMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("inService", 1),
          ("maintenance", 2))
    )


_CGgsnServiceMode_Type.__name__ = "Integer32"
_CGgsnServiceMode_Object = MibScalar
cGgsnServiceMode = _CGgsnServiceMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 12),
    _CGgsnServiceMode_Type()
)
cGgsnServiceMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnServiceMode.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnServiceMode.setDescription("GGSN supports this GPRS service mode for maintenance purposes. Two modes are supported in GGSN, operational and maintenance mode. 'inService' mode represents nominal operation, and there will be no change in the way the GGSN operates. 'maintenance' mode imposes restrictions, such as some of the configurations allowed by the GGSN, and no new PDPs will be accepted. 'maintenance' mode can be useful to make some changes to the configuration of the GGSN without affecting the existing PDPs. 'maintenance' mode gloablly applies to the GGSN, which means the whole box will be put in maintenance mode. There also exists APN level maintenance mode, which is defined in CISCO-GPRS_ACC-PT-MIB, and charging maintenance mode which is defined in CISCO-GPRS-CHARGING-MIB, which is out of scope of this MIB. Internally GGSN maintains three states (inService, maintenance and outOfService ), which can be viewed with cGgsnServiceModeStatus. The SNMP entity generates notification when switching modes. It uses the cGgsnInServiceNotif and cGgsnMaintenanceNotif for this purpose.")
_CGgsnPlmnTable_Object = MibTable
cGgsnPlmnTable = _CGgsnPlmnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 13)
)
if mibBuilder.loadTexts:
    cGgsnPlmnTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnTable.setDescription("Mobile Country Code (MCC) and Mobile Network Code (MNC) together identify a GPRS PLMN of an operator. PLMN Ids other than home PLMNs are considered as foreign. There will be some situations where some foreign PLMNs has to be treated as trusted PLMNs. This table contains the list of PLMNs, there can be one home PLMN entry and multiple trusted PLMN entry.")
_CGgsnPlmnEntry_Object = MibTableRow
cGgsnPlmnEntry = _CGgsnPlmnEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 13, 1)
)
cGgsnPlmnEntry.setIndexNames(
    (0, "CISCO-GGSN-MIB", "cGgsnPlmnMcc"),
    (0, "CISCO-GGSN-MIB", "cGgsnPlmnMnc"),
)
if mibBuilder.loadTexts:
    cGgsnPlmnEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnEntry.setDescription("Entry containing list of home PLMN Ids and the Trusted PLMN Ids.")


class _CGgsnPlmnMcc_Type(SnmpAdminString):
    """Custom type cGgsnPlmnMcc based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(3, 3),
    )
    fixed_length = 3


_CGgsnPlmnMcc_Type.__name__ = "SnmpAdminString"
_CGgsnPlmnMcc_Object = MibTableColumn
cGgsnPlmnMcc = _CGgsnPlmnMcc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 13, 1, 1),
    _CGgsnPlmnMcc_Type()
)
cGgsnPlmnMcc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnPlmnMcc.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnMcc.setReference("Digital cellular telecommunications system (Phase 2+); Numbering, addressing and identification (GSM 03.03 version 7.3.0 Release 1998) Available SMG only")
if mibBuilder.loadTexts:
    cGgsnPlmnMcc.setDescription("The Mobile Country Code (MCC) is part of the PLMN Id.")


class _CGgsnPlmnMnc_Type(SnmpAdminString):
    """Custom type cGgsnPlmnMnc based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 3),
    )


_CGgsnPlmnMnc_Type.__name__ = "SnmpAdminString"
_CGgsnPlmnMnc_Object = MibTableColumn
cGgsnPlmnMnc = _CGgsnPlmnMnc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 13, 1, 2),
    _CGgsnPlmnMnc_Type()
)
cGgsnPlmnMnc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnPlmnMnc.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnMnc.setReference("Digital cellular telecommunications system (Phase 2+); Numbering, addressing and identification (GSM 03.03 version 7.3.0 Release 1998) Available SMG only")
if mibBuilder.loadTexts:
    cGgsnPlmnMnc.setDescription("The Mobile Network Code (MNC) is part of the PLMN Id.")
_CGgsnPlmnRowStatus_Type = RowStatus
_CGgsnPlmnRowStatus_Object = MibTableColumn
cGgsnPlmnRowStatus = _CGgsnPlmnRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 13, 1, 3),
    _CGgsnPlmnRowStatus_Type()
)
cGgsnPlmnRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPlmnRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo'. To delete a row, set this object to 'destroy'. To modify a row, the row needs to be deleted and created fresh with new values.")


class _CGgsnPlmnScope_Type(Integer32):
    """Custom type cGgsnPlmnScope based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("home", 1),
          ("trusted", 2))
    )


_CGgsnPlmnScope_Type.__name__ = "Integer32"
_CGgsnPlmnScope_Object = MibTableColumn
cGgsnPlmnScope = _CGgsnPlmnScope_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 13, 1, 4),
    _CGgsnPlmnScope_Type()
)
cGgsnPlmnScope.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnPlmnScope.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPlmnScope.setDescription("This object specifies whether the PLMN is home or trusted. Only one PLMN entry can be home")


class _CGgsnSessionTimeout_Type(Unsigned32):
    """Custom type cGgsnSessionTimeout based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(30, 4294967),
    )


_CGgsnSessionTimeout_Type.__name__ = "Unsigned32"
_CGgsnSessionTimeout_Object = MibScalar
cGgsnSessionTimeout = _CGgsnSessionTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 14),
    _CGgsnSessionTimeout_Type()
)
cGgsnSessionTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnSessionTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSessionTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cGgsnSessionTimeout.setDescription("This object specifies the PDP context timeout value. The PDP context will be terminated after this timer expiry. The value present in this will have meaning when the object cGgsnRadAttrSessTimeout is set to 'true' and if the attribute#27 not received from the AAA.")


class _CGgsnThruputIntervalOne_Type(Unsigned32):
    """Custom type cGgsnThruputIntervalOne based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CGgsnThruputIntervalOne_Type.__name__ = "Unsigned32"
_CGgsnThruputIntervalOne_Object = MibScalar
cGgsnThruputIntervalOne = _CGgsnThruputIntervalOne_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 15),
    _CGgsnThruputIntervalOne_Type()
)
cGgsnThruputIntervalOne.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnThruputIntervalOne.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnThruputIntervalOne.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnThruputIntervalOne.setDescription("This object and cGgsnThruputIntervalTwo specifies the interval at which the data throughput needs to be collected per APN/SGSN. Once this object is set to some valid value, the data throughput collections gets started for per configured APN and per PATH created. The data throughput collection is updated periodically (each expiry of configured throughput interval) to the corresponding objects (cGgsnSgsnStatTable for per SGSN and cgprsAccPtThruputStatsTable for per APN). When this object is set to '0', the collection for this interval get stopped and the data related to this interval is deleted from the tables (cGgsnSgsnStatTable and cgprsAccPtThruputStatsTable). INCONSISTENT value SNMP error will happen when trying to set cGgsnThruputIntervalOne and cGgsnThruputIntervalTwo with same value expect '0'. Setting the same value to the same object will reset the value / collection status for that interval.")


class _CGgsnThruputIntervalTwo_Type(Unsigned32):
    """Custom type cGgsnThruputIntervalTwo based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CGgsnThruputIntervalTwo_Type.__name__ = "Unsigned32"
_CGgsnThruputIntervalTwo_Object = MibScalar
cGgsnThruputIntervalTwo = _CGgsnThruputIntervalTwo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 16),
    _CGgsnThruputIntervalTwo_Type()
)
cGgsnThruputIntervalTwo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnThruputIntervalTwo.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnThruputIntervalTwo.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnThruputIntervalTwo.setDescription("This object specifies the time interval TWO for collecting the throughput per APN/SGSN. This object is same as cGgsnThruputIntervalOne. It's just an option for a second throughput collection for a different throughput interval time. The value 0 means the timer TWO will be disabled. INCONSISTENT value SNMP error will happen when trying to set cGgsnThruputIntervalOne and cGgsnThruputIntervalTwo with same value expect '0'. Setting the same value to the same object will reset the value / collection status for that interval.")


class _CGgsnCompliance3GppGgsn_Type(Integer32):
    """Custom type cGgsnCompliance3GppGgsn based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("default", 0),
          ("release40", 1))
    )


_CGgsnCompliance3GppGgsn_Type.__name__ = "Integer32"
_CGgsnCompliance3GppGgsn_Object = MibScalar
cGgsnCompliance3GppGgsn = _CGgsnCompliance3GppGgsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 17),
    _CGgsnCompliance3GppGgsn_Type()
)
cGgsnCompliance3GppGgsn.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnCompliance3GppGgsn.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnCompliance3GppGgsn.setReference("3GPP TS 29.060 v3.15.0/v4.6.0/v5.4.0")
if mibBuilder.loadTexts:
    cGgsnCompliance3GppGgsn.setDescription("This object specifies the compliance level for the particular GGSN version present in cGgsnVersion. This object can be used to set back the compliance level to the previous GGSN version. When set to 'default', the compliance level for that GGSN version indicated by the object cGgsnVersion will be considered. Currently, when the cGgsnVersion is holding a value of 'release50', the compliance level can be set back to 'release40'. This object is deprecated as the standard GGSN 8.0 release deprecated this configuration.")


class _CGgsnCreateReqV1UpdExistPdp_Type(TruthValue):
    """Custom type cGgsnCreateReqV1UpdExistPdp based on TruthValue"""
    defaultValue = 2


_CGgsnCreateReqV1UpdExistPdp_Type.__name__ = "TruthValue"
_CGgsnCreateReqV1UpdExistPdp_Object = MibScalar
cGgsnCreateReqV1UpdExistPdp = _CGgsnCreateReqV1UpdExistPdp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 18),
    _CGgsnCreateReqV1UpdExistPdp_Type()
)
cGgsnCreateReqV1UpdExistPdp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnCreateReqV1UpdExistPdp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnCreateReqV1UpdExistPdp.setReference("3GPP TS 29.060 v3.15.0/v4.6.0/v5.4.0")
if mibBuilder.loadTexts:
    cGgsnCreateReqV1UpdExistPdp.setDescription("This object is used for backward compatibility due to to implementation of CR 311. CR 311: The SGSN shall not send a Create PDP Context Request for an already active context. If a new Create PDP Context Request is incoming on TEID 0 for an already active PDP context, this Create PDP Context Request must be considered related to a new session. The existing PDP context shall be torn down locally, and the associated PDP contexts deleted locally, before the new session is created. If a new Create PDP Context Request is incoming on a TEID which is different from 0 and this TEID is already allocated to one or more activated PDP contexts, and the NSAPI IE value in this message matches the NSAPI value of an active PDP context, the GGSN shall send back a Create PDP Context Response with a rejection cause code. It is implementation dependent deciding whether to teardown or keep the existing PDP context. 'false' - The changes due to CR 311 will be applicable. 'true' - The changes due to CR 311 will not be taken into account. This object has no meaning when the object cGgsnCompliance3GppGgsn holds a value of 'release40'. This object is deprecated as the standerd GGSN release 5.2 deprecated this configuration.")


class _CGgsnRadAttrSessTimeout_Type(TruthValue):
    """Custom type cGgsnRadAttrSessTimeout based on TruthValue"""
    defaultValue = 2


_CGgsnRadAttrSessTimeout_Type.__name__ = "TruthValue"
_CGgsnRadAttrSessTimeout_Object = MibScalar
cGgsnRadAttrSessTimeout = _CGgsnRadAttrSessTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 19),
    _CGgsnRadAttrSessTimeout_Type()
)
cGgsnRadAttrSessTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnRadAttrSessTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnRadAttrSessTimeout.setDescription("This object is used for enabling the session timeout feature on the global (router) level set using cGgsnSessionTimeout, APN level (cgprsAccPtAbsoluteSessionTimer, which is defined in CISCO-GPRS-ACC-PT-MIB and is outside the scope of this MIB) and also parse the RADIUS attribute #27 present in the access-accept request. 'true' - Session timeout is enabled. 'false' - Session timeout is disabled.")


class _CGgsnDownlinkVerifyMsDisable_Type(TruthValue):
    """Custom type cGgsnDownlinkVerifyMsDisable based on TruthValue"""
    defaultValue = 2


_CGgsnDownlinkVerifyMsDisable_Type.__name__ = "TruthValue"
_CGgsnDownlinkVerifyMsDisable_Object = MibScalar
cGgsnDownlinkVerifyMsDisable = _CGgsnDownlinkVerifyMsDisable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 20),
    _CGgsnDownlinkVerifyMsDisable_Type()
)
cGgsnDownlinkVerifyMsDisable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnDownlinkVerifyMsDisable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnDownlinkVerifyMsDisable.setDescription("This object enables the feature which will allow the GGSN to route IP packets beyond MS. This works only if a static route is added in GGSN to the node beyond the MS. On enabling this feature, GGSN will route the packets in both process switch path and cef switch path. This is supported only for IP PDP type. This feature has some limitations: - This is not scalable, since the operator has to add static route to all the node beyond the MS. - Only works for MS having static address. - In case of GTPv1 the MS has to select TFT's so as to allow traffic flow in the downlink direction. - IP address assignment/Radius for the devices behind the MS needs to be done within the scope of that network; the GGSN will not provide this facility in anyway for the hosts behind the MS. - In case for MWAM and Cat6500/7600 environment, the static route should be added only on that particular GGSN on the MWAM from where the MS is reachable. 'true' - Routing beyond MS is enabled. 'false' - Routing beyond MS is disabled.")


class _CGgsnSlbMode_Type(Integer32):
    """Custom type cGgsnSlbMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("directed", 1),
          ("dispatched", 2))
    )


_CGgsnSlbMode_Type.__name__ = "Integer32"
_CGgsnSlbMode_Object = MibScalar
cGgsnSlbMode = _CGgsnSlbMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 21),
    _CGgsnSlbMode_Type()
)
cGgsnSlbMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnSlbMode.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbMode.setDescription("GTP SLB can operate in two modes-dispatched and directed. - 'dispatched' mode: It forwards the create request without changing the destination IP address (vserver address) and the create response comes from the same (vserver) address. - 'directed' mode: It changes the destination IP address to that of GGSN's VT and the create response comes from the GGSN VT.")


class _CGgsnSlbNotif_Type(Integer32):
    """Custom type cGgsnSlbNotif based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("cacFailure", 1),
          ("sessionDeletion", 2))
    )


_CGgsnSlbNotif_Type.__name__ = "Integer32"
_CGgsnSlbNotif_Object = MibScalar
cGgsnSlbNotif = _CGgsnSlbNotif_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 22),
    _CGgsnSlbNotif_Type()
)
cGgsnSlbNotif.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnSlbNotif.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnSlbNotif.setDescription("This object is used to enable or disable the GGSN behavior of sending CAC failure notification to SLB, or session failure notification to SLB. If this object is set to cacFailure(1), then this object is required to enable the feature in the dispatched mode of operation of SLB. If this object is set to sessionDeletion(2), then GGSN will send delete notification message to SLB when the last PDP associated with a IMSI is deleted. This object is deprecated by cGgsnSlbNotifyCacFailure and cGgsnSlbNotifySessionDeletion.")
_CGgsnSlbVserverTable_Object = MibTable
cGgsnSlbVserverTable = _CGgsnSlbVserverTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 23)
)
if mibBuilder.loadTexts:
    cGgsnSlbVserverTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbVserverTable.setDescription("This table includes the different virtual servers (IP address of virtual servers) and the elements gives the interface to reach these servers. The table is indexed on the vserver address. The table objects can be modified, when the RowStatus (cGgsnSlbVserRowStatus) is active.")
_CGgsnSlbVserverEntry_Object = MibTableRow
cGgsnSlbVserverEntry = _CGgsnSlbVserverEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 23, 1)
)
cGgsnSlbVserverEntry.setIndexNames(
    (0, "CISCO-GGSN-MIB", "cGgsnSlbVserAddrType"),
    (0, "CISCO-GGSN-MIB", "cGgsnSlbVserAddress"),
)
if mibBuilder.loadTexts:
    cGgsnSlbVserverEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbVserverEntry.setDescription("Entry contains the Virtual server details(IP address type, IP address)and next hop address and VRF name.")
_CGgsnSlbVserAddrType_Type = InetAddressType
_CGgsnSlbVserAddrType_Object = MibTableColumn
cGgsnSlbVserAddrType = _CGgsnSlbVserAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 23, 1, 1),
    _CGgsnSlbVserAddrType_Type()
)
cGgsnSlbVserAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnSlbVserAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbVserAddrType.setDescription("This object specifies the address type of the vserver.")


class _CGgsnSlbVserAddress_Type(InetAddress):
    """Custom type cGgsnSlbVserAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 20),
    )


_CGgsnSlbVserAddress_Type.__name__ = "InetAddress"
_CGgsnSlbVserAddress_Object = MibTableColumn
cGgsnSlbVserAddress = _CGgsnSlbVserAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 23, 1, 2),
    _CGgsnSlbVserAddress_Type()
)
cGgsnSlbVserAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnSlbVserAddress.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbVserAddress.setDescription("This object specifies the address of GTP vservers. It is required only in directed mode. If SLB is running in directed mode and this object is not configured, then the feature remains disabled. If SLB is running in the dispatched mode, the vserver that forwarded the create request is known to the GGSN and thus it is possible to send the notification directly to the vserver.")


class _CGgsnSlbVserNextHopAddrType_Type(InetAddressType):
    """Custom type cGgsnSlbVserNextHopAddrType based on InetAddressType"""
    defaultValue = 1


_CGgsnSlbVserNextHopAddrType_Type.__name__ = "InetAddressType"
_CGgsnSlbVserNextHopAddrType_Object = MibTableColumn
cGgsnSlbVserNextHopAddrType = _CGgsnSlbVserNextHopAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 23, 1, 3),
    _CGgsnSlbVserNextHopAddrType_Type()
)
cGgsnSlbVserNextHopAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSlbVserNextHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbVserNextHopAddrType.setDescription("This object specifies the IP address type to reach the virtual server.")


class _CGgsnSlbVserNextHopAddress_Type(InetAddress):
    """Custom type cGgsnSlbVserNextHopAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 20),
    )


_CGgsnSlbVserNextHopAddress_Type.__name__ = "InetAddress"
_CGgsnSlbVserNextHopAddress_Object = MibTableColumn
cGgsnSlbVserNextHopAddress = _CGgsnSlbVserNextHopAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 23, 1, 4),
    _CGgsnSlbVserNextHopAddress_Type()
)
cGgsnSlbVserNextHopAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSlbVserNextHopAddress.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbVserNextHopAddress.setDescription("This object specifies the IP address to reach the vserver.")
_CGgsnSlbVserVrfName_Type = SnmpAdminString
_CGgsnSlbVserVrfName_Object = MibTableColumn
cGgsnSlbVserVrfName = _CGgsnSlbVserVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 23, 1, 5),
    _CGgsnSlbVserVrfName_Type()
)
cGgsnSlbVserVrfName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSlbVserVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbVserVrfName.setDescription("This object specifies the VRF name on an interface on GGSN connected to SLB, to reach the vserver.")
_CGgsnSlbVserRowStatus_Type = RowStatus
_CGgsnSlbVserRowStatus_Object = MibTableColumn
cGgsnSlbVserRowStatus = _CGgsnSlbVserRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 23, 1, 6),
    _CGgsnSlbVserRowStatus_Type()
)
cGgsnSlbVserRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnSlbVserRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbVserRowStatus.setDescription("This object will create new row into the table or deletes the existing one. To create a row, set this object to 'createAndGo(4)'. To delete a row, set this object to 'destroy(6)'.")


class _CGgsnSlbNotifyCacFailure_Type(TruthValue):
    """Custom type cGgsnSlbNotifyCacFailure based on TruthValue"""
    defaultValue = 2


_CGgsnSlbNotifyCacFailure_Type.__name__ = "TruthValue"
_CGgsnSlbNotifyCacFailure_Object = MibScalar
cGgsnSlbNotifyCacFailure = _CGgsnSlbNotifyCacFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 24),
    _CGgsnSlbNotifyCacFailure_Type()
)
cGgsnSlbNotifyCacFailure.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnSlbNotifyCacFailure.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbNotifyCacFailure.setDescription("This object is used to enable or disable the GGSN behavior of sending CAC failure notification to SLB. CAC fails on GGSN if either the maximum number of PDPs reaches limit or there is not enough bandwidth for the traffic class for the APN. If this object is set to 'true', GGSN sends the notification to all the SLB vservers when UMTS CAC fails.")


class _CGgsnSlbNotifySessionDeletion_Type(TruthValue):
    """Custom type cGgsnSlbNotifySessionDeletion based on TruthValue"""
    defaultValue = 2


_CGgsnSlbNotifySessionDeletion_Type.__name__ = "TruthValue"
_CGgsnSlbNotifySessionDeletion_Object = MibScalar
cGgsnSlbNotifySessionDeletion = _CGgsnSlbNotifySessionDeletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 3, 25),
    _CGgsnSlbNotifySessionDeletion_Type()
)
cGgsnSlbNotifySessionDeletion.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnSlbNotifySessionDeletion.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnSlbNotifySessionDeletion.setDescription("This object is used to enable or disable the GGSN behavior of sending session deletion notification to SLB. If this object is set to 'true', GGSN sends delete notification message to SLB when the last PDP associated with a IMSI is deleted.")
_CGgsnStatus_ObjectIdentity = ObjectIdentity
cGgsnStatus = _CGgsnStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4)
)


class _CGgsnVersion_Type(Integer32):
    """Custom type cGgsnVersion based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("release14", 1),
          ("release30", 2),
          ("release40", 3),
          ("release31", 4),
          ("release50", 5),
          ("release60", 6),
          ("release70", 7),
          ("release80", 8),
          ("release90", 9),
          ("release100", 10))
    )


_CGgsnVersion_Type.__name__ = "Integer32"
_CGgsnVersion_Object = MibScalar
cGgsnVersion = _CGgsnVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 1),
    _CGgsnVersion_Type()
)
cGgsnVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnVersion.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnVersion.setDescription("This object specifies the which release of GPRS image is currently running on the GGSN.")
_CGgsnActiveNetworkInitPdps_Type = Gauge32
_CGgsnActiveNetworkInitPdps_Object = MibScalar
cGgsnActiveNetworkInitPdps = _CGgsnActiveNetworkInitPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 2),
    _CGgsnActiveNetworkInitPdps_Type()
)
cGgsnActiveNetworkInitPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnActiveNetworkInitPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnActiveNetworkInitPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnActiveNetworkInitPdps.setDescription("This object represents the number of network initiated PDP contexts that are currently active. Trigger Condition: This counter is incremented / decremented by the create/delete PDP context request message respectively.")
_CGgsnActivePppPdps_Type = Gauge32
_CGgsnActivePppPdps_Object = MibScalar
cGgsnActivePppPdps = _CGgsnActivePppPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 3),
    _CGgsnActivePppPdps_Type()
)
cGgsnActivePppPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnActivePppPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnActivePppPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnActivePppPdps.setDescription("This object represents the number of PPP PDP contexts that are currently active. Trigger Condition: This counter is incremented / decremented by the create/delete PPP PDP context request message respectively.")
_CGgsnActivePppRegenPdps_Type = Gauge32
_CGgsnActivePppRegenPdps_Object = MibScalar
cGgsnActivePppRegenPdps = _CGgsnActivePppRegenPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 4),
    _CGgsnActivePppRegenPdps_Type()
)
cGgsnActivePppRegenPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnActivePppRegenPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnActivePppRegenPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnActivePppRegenPdps.setDescription("This object represents the number of PPP-Regen PDP contexts that are currently active. Trigger Condition: This counter is incremented / decremented by the create/delete PPP Regeneration PDP context request message respectively.")
_CGgsnPendingPppRegenPdps_Type = Gauge32
_CGgsnPendingPppRegenPdps_Object = MibScalar
cGgsnPendingPppRegenPdps = _CGgsnPendingPppRegenPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 5),
    _CGgsnPendingPppRegenPdps_Type()
)
cGgsnPendingPppRegenPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnPendingPppRegenPdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPendingPppRegenPdps.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnPendingPppRegenPdps.setDescription("This object represents the current number of pending PPP regeneration sessions. Trigger Condition: This counter is triggered by the create PPP Regeneration PDP context request message.")
_CGgsnActiveGtpVersion0Pdps_Type = Gauge32
_CGgsnActiveGtpVersion0Pdps_Object = MibScalar
cGgsnActiveGtpVersion0Pdps = _CGgsnActiveGtpVersion0Pdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 6),
    _CGgsnActiveGtpVersion0Pdps_Type()
)
cGgsnActiveGtpVersion0Pdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnActiveGtpVersion0Pdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnActiveGtpVersion0Pdps.setDescription("This object represents the current number of active GTP v0 PDP contexts. Trigger Condition: This counter is incremented / decremented by the create/delete PDP context request message respectively.")
_CGgsnActiveGtpVersion1Pdps_Type = Gauge32
_CGgsnActiveGtpVersion1Pdps_Object = MibScalar
cGgsnActiveGtpVersion1Pdps = _CGgsnActiveGtpVersion1Pdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 7),
    _CGgsnActiveGtpVersion1Pdps_Type()
)
cGgsnActiveGtpVersion1Pdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnActiveGtpVersion1Pdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnActiveGtpVersion1Pdps.setDescription("This object represents the current number of active GTP v1 PDP contexts. Trigger Condition: This counter is incremented / decremented by the create/delete PDP context request message respectively.")
_CGgsnGtpEncapInterface_Type = InterfaceIndexOrZero
_CGgsnGtpEncapInterface_Object = MibScalar
cGgsnGtpEncapInterface = _CGgsnGtpEncapInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 8),
    _CGgsnGtpEncapInterface_Type()
)
cGgsnGtpEncapInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnGtpEncapInterface.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnGtpEncapInterface.setDescription("This object represents the ifIndex of the interface on which gtp encapsulation is configured. Only one interface can be configured with gtp encapsulation on the GGSN. A zero value indicates that no interface is configured with gtp encapsulation.")


class _CGgsnServiceModeStatus_Type(Integer32):
    """Custom type cGgsnServiceModeStatus based on Integer32"""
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
        *(("inService", 1),
          ("maintenance", 2),
          ("outOfServiceInProgress", 3),
          ("outOfService", 4))
    )


_CGgsnServiceModeStatus_Type.__name__ = "Integer32"
_CGgsnServiceModeStatus_Object = MibScalar
cGgsnServiceModeStatus = _CGgsnServiceModeStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 9),
    _CGgsnServiceModeStatus_Type()
)
cGgsnServiceModeStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnServiceModeStatus.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnServiceModeStatus.setDescription("This object represents the internal service mode which GGSN maintains. The service switching is done with object cGgsnServiceMode.")
_CGgsnConfigVersion_Type = SnmpAdminString
_CGgsnConfigVersion_Object = MibScalar
cGgsnConfigVersion = _CGgsnConfigVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 10),
    _CGgsnConfigVersion_Type()
)
cGgsnConfigVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnConfigVersion.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnConfigVersion.setDescription("This object specifies the config version of GPRS image. The value of this object will be of the form Version.Release.Maintenence. This object provides information on the ability of the devices to support configuration operations.")
_CGgsnPrepaidPDPs_Type = Gauge32
_CGgsnPrepaidPDPs_Object = MibScalar
cGgsnPrepaidPDPs = _CGgsnPrepaidPDPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 11),
    _CGgsnPrepaidPDPs_Type()
)
cGgsnPrepaidPDPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnPrepaidPDPs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPrepaidPDPs.setDescription("This object specifies the number of prepaid PDPs created since the last clearance of statistics (GPRS service aware statistics).")
_CGgsnPostpaidPDPs_Type = Gauge32
_CGgsnPostpaidPDPs_Object = MibScalar
cGgsnPostpaidPDPs = _CGgsnPostpaidPDPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 12),
    _CGgsnPostpaidPDPs_Type()
)
cGgsnPostpaidPDPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnPostpaidPDPs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPostpaidPDPs.setDescription("This object specifies the current number of postpaid PDPs, created since the last clearance of statistics (GPRS service aware statistics).")
_CGgsnActivatedIpv6Gtpv0Pdp_Type = Gauge32
_CGgsnActivatedIpv6Gtpv0Pdp_Object = MibScalar
cGgsnActivatedIpv6Gtpv0Pdp = _CGgsnActivatedIpv6Gtpv0Pdp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 13),
    _CGgsnActivatedIpv6Gtpv0Pdp_Type()
)
cGgsnActivatedIpv6Gtpv0Pdp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnActivatedIpv6Gtpv0Pdp.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnActivatedIpv6Gtpv0Pdp.setUnits("PDPs")
if mibBuilder.loadTexts:
    cGgsnActivatedIpv6Gtpv0Pdp.setDescription("This object represents the current number of active GTP v0 ipv6 PDP contexts. Trigger Condition: This counter is incremented by the create PDP context request and decremented by the delete PDP context request message.")
_CGgsnActivatedIpv6Gtpv1Pdp_Type = Gauge32
_CGgsnActivatedIpv6Gtpv1Pdp_Object = MibScalar
cGgsnActivatedIpv6Gtpv1Pdp = _CGgsnActivatedIpv6Gtpv1Pdp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 14),
    _CGgsnActivatedIpv6Gtpv1Pdp_Type()
)
cGgsnActivatedIpv6Gtpv1Pdp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnActivatedIpv6Gtpv1Pdp.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnActivatedIpv6Gtpv1Pdp.setUnits("PDPs")
if mibBuilder.loadTexts:
    cGgsnActivatedIpv6Gtpv1Pdp.setDescription("This object represents the current number of active GTP v1 ipv6 PDP contexts. Trigger Condition: This counter is incremented by the create PDP context request and decremented by the delete PDP context request message.")
_CGgsnActivatedIpv6Ms_Type = Gauge32
_CGgsnActivatedIpv6Ms_Object = MibScalar
cGgsnActivatedIpv6Ms = _CGgsnActivatedIpv6Ms_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 15),
    _CGgsnActivatedIpv6Ms_Type()
)
cGgsnActivatedIpv6Ms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnActivatedIpv6Ms.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnActivatedIpv6Ms.setUnits("PDPs")
if mibBuilder.loadTexts:
    cGgsnActivatedIpv6Ms.setDescription("This object represents the current number of MS with active IPv6 PDPs.")
_CGgsnGtpEncapsuTable_Object = MibTable
cGgsnGtpEncapsuTable = _CGgsnGtpEncapsuTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 16)
)
if mibBuilder.loadTexts:
    cGgsnGtpEncapsuTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnGtpEncapsuTable.setDescription("This table contains information about ifIndex of the interfaces on which gtp encapsulation is configured.")
_CGgsnGtpEncapsuEntry_Object = MibTableRow
cGgsnGtpEncapsuEntry = _CGgsnGtpEncapsuEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 16, 1)
)
cGgsnGtpEncapsuEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cGgsnGtpEncapsuEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnGtpEncapsuEntry.setDescription("The cGgsnGtpEncapsuEntry represents the ifIndex of the interface on which gtp encapsulation is configured. Only one interface can be configured with gtp encapsulation on the GGSN. Entry in the table created whenever interface is configured with gtp encapsulation, Entry is deleted whenever unconfiguring the gtp encapsulation from the interface.")
_CGgsnGtpEncapsuInterface_Type = InterfaceIndexOrZero
_CGgsnGtpEncapsuInterface_Object = MibTableColumn
cGgsnGtpEncapsuInterface = _CGgsnGtpEncapsuInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 4, 16, 1, 1),
    _CGgsnGtpEncapsuInterface_Type()
)
cGgsnGtpEncapsuInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnGtpEncapsuInterface.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnGtpEncapsuInterface.setDescription("This object represents the ifIndex of the interface on which gtp encapsulation is configured. Only one interface can be configured with gtp encapsulation on the GGSN. A zero value indicates that no interface is configured with gtp encapsulation.")
_CGgsnNotifInfo_ObjectIdentity = ObjectIdentity
cGgsnNotifInfo = _CGgsnNotifInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 5)
)
_CGgsnPdfServerAddrType_Type = InetAddressType
_CGgsnPdfServerAddrType_Object = MibScalar
cGgsnPdfServerAddrType = _CGgsnPdfServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 5, 1),
    _CGgsnPdfServerAddrType_Type()
)
cGgsnPdfServerAddrType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnPdfServerAddrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfServerAddrType.setDescription("This object specifies the type of IP address of the PDF server.")
_CGgsnPdfServerAddr_Type = InetAddress
_CGgsnPdfServerAddr_Object = MibScalar
cGgsnPdfServerAddr = _CGgsnPdfServerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 5, 2),
    _CGgsnPdfServerAddr_Type()
)
cGgsnPdfServerAddr.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnPdfServerAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnPdfServerAddr.setDescription("This object specifies the IP address of the PDF server. The type of this address is specified by the object cGgsnPdfServerAddrType.")


class _CGgsnNotifAccessPointName_Type(SnmpAdminString):
    """Custom type cGgsnNotifAccessPointName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CGgsnNotifAccessPointName_Type.__name__ = "SnmpAdminString"
_CGgsnNotifAccessPointName_Object = MibScalar
cGgsnNotifAccessPointName = _CGgsnNotifAccessPointName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 5, 3),
    _CGgsnNotifAccessPointName_Type()
)
cGgsnNotifAccessPointName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnNotifAccessPointName.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnNotifAccessPointName.setDescription("This object specifies the Access Point Name and is used specify the name in the cGgsnAccessPointNameNotif notification.")


class _CGgsnNotifPdpImsi_Type(SnmpAdminString):
    """Custom type cGgsnNotifPdpImsi based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 8),
    )


_CGgsnNotifPdpImsi_Type.__name__ = "SnmpAdminString"
_CGgsnNotifPdpImsi_Object = MibScalar
cGgsnNotifPdpImsi = _CGgsnNotifPdpImsi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 5, 4),
    _CGgsnNotifPdpImsi_Type()
)
cGgsnNotifPdpImsi.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnNotifPdpImsi.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnNotifPdpImsi.setDescription("This object specifies the International Mobile Subscriber Identity (IMSI) of the user for whom the notification is generated. This object is used to specify IMSI of the user in the cGgsnPacketDataProtocolNotif notification.")


class _CGgsnGlobalErrorTypes_Type(Integer32):
    """Custom type cGgsnGlobalErrorTypes based on Integer32"""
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
        *(("ggsnServiceUp", 1),
          ("ggsnServiceDown", 2),
          ("mapSgsnUp", 3),
          ("mapSgsnDown", 4),
          ("noDHCPServer", 5))
    )


_CGgsnGlobalErrorTypes_Type.__name__ = "Integer32"
_CGgsnGlobalErrorTypes_Object = MibScalar
cGgsnGlobalErrorTypes = _CGgsnGlobalErrorTypes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 5, 5),
    _CGgsnGlobalErrorTypes_Type()
)
cGgsnGlobalErrorTypes.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnGlobalErrorTypes.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnGlobalErrorTypes.setDescription("This object indicates the types of global errors as follows. 'ggsnServiceUp' - GGSN service has started 'ggsnServiceDown' - GGSN service is shutdown 'mapSgsnUp' - MAP-SGSN service has started 'mapSgsnDown' - MAP-SGSN service is shutdown 'noDHCPServer' -- DHCP server is not configured")


class _CGgsnAccessPointErrorTypes_Type(Integer32):
    """Custom type cGgsnAccessPointErrorTypes based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noRadius", 1),
          ("ipAllocationFail", 2),
          ("apnUnreachable", 3))
    )


_CGgsnAccessPointErrorTypes_Type.__name__ = "Integer32"
_CGgsnAccessPointErrorTypes_Object = MibScalar
cGgsnAccessPointErrorTypes = _CGgsnAccessPointErrorTypes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 5, 6),
    _CGgsnAccessPointErrorTypes_Type()
)
cGgsnAccessPointErrorTypes.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnAccessPointErrorTypes.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnAccessPointErrorTypes.setDescription("This object indicates the types access point errors as follows. 'noRadius' - RADIUS Server is not configured. 'ipAllocationFail' - Unable to allocate IP address. 'apnUnreachable' - Unable to reach access point.")


class _CGgsnPacketDataProtoErrorTypes_Type(Integer32):
    """Custom type cGgsnPacketDataProtoErrorTypes based on Integer32"""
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
        *(("noResource", 1),
          ("authenticationFail", 2),
          ("ccrInitFail", 3),
          ("quotaPushFail", 4))
    )


_CGgsnPacketDataProtoErrorTypes_Type.__name__ = "Integer32"
_CGgsnPacketDataProtoErrorTypes_Object = MibScalar
cGgsnPacketDataProtoErrorTypes = _CGgsnPacketDataProtoErrorTypes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 5, 7),
    _CGgsnPacketDataProtoErrorTypes_Type()
)
cGgsnPacketDataProtoErrorTypes.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnPacketDataProtoErrorTypes.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnPacketDataProtoErrorTypes.setDescription("This object indicates the types of Packet Data Protocol errors as follows. 'noResource' - Mobile Station initiated PDP count reaches the specified limit or Network initiated PDP count reaches the specified limit. 'authenticationFail' - Authentication failed. 'ccrInitFail' - CCR(initial)is sent to diameter server, and Tx timer expires before getting CCA (initial) response. The action on the PDP context creation is determined by the configured failure handling, as specified in cGgsnSADccaCcfh object in CISCO-GGSN-SERVICE-AWARE-MIB. 'quotaPushFail' - Quota Push failed, when the path between CSG-QS is down or when CSG sends a negative Response for quota push request.")
_CGgsnNotifPdpMsisdn_Type = SnmpAdminString
_CGgsnNotifPdpMsisdn_Object = MibScalar
cGgsnNotifPdpMsisdn = _CGgsnNotifPdpMsisdn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 1, 5, 8),
    _CGgsnNotifPdpMsisdn_Type()
)
cGgsnNotifPdpMsisdn.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnNotifPdpMsisdn.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnNotifPdpMsisdn.setDescription("This object specifies the Mobile Subscriber ISDN (MSISDN) value of the user for whom the notification is generated. This object is used to specify MSISDN of the user in the cGgsnPacketDataProtocolNotif notification.")
_CGgsnNotifPrefix_ObjectIdentity = ObjectIdentity
cGgsnNotifPrefix = _CGgsnNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 2)
)
_CGgsnNotifications_ObjectIdentity = ObjectIdentity
cGgsnNotifications = _CGgsnNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 2, 0)
)
_CGgsnMIBConformances_ObjectIdentity = ObjectIdentity
cGgsnMIBConformances = _CGgsnMIBConformances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3)
)
_CGgsnMIBCompliances_ObjectIdentity = ObjectIdentity
cGgsnMIBCompliances = _CGgsnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 1)
)
_CGgsnMIBGroups_ObjectIdentity = ObjectIdentity
cGgsnMIBGroups = _CGgsnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2)
)

# Managed Objects groups

cGgsnStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 1)
)
cGgsnStatisticsGroup.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnSentSigMessages"),
        ("CISCO-GGSN-MIB", "cGgsnReceivedSigMessages"),
        ("CISCO-GGSN-MIB", "cGgsnUnexpectedSigMessages"),
        ("CISCO-GGSN-MIB", "cGgsnSentGPDUs"),
        ("CISCO-GGSN-MIB", "cGgsnReceivedGPDUs"),
        ("CISCO-GGSN-MIB", "cGgsnSentGPDUOctets"),
        ("CISCO-GGSN-MIB", "cGgsnReceivedGPDUOctets"),
        ("CISCO-GGSN-MIB", "cGgsnUnexpectedGPDUs"),
        ("CISCO-GGSN-MIB", "cGgsnActivationRejectedPdps"),
        ("CISCO-GGSN-MIB", "cGgsnOutOfResourcePdps"),
        ("CISCO-GGSN-MIB", "cGgsnParserErrorMessages"),
        ("CISCO-GGSN-MIB", "cGgsnTotalCreatedPdps"),
        ("CISCO-GGSN-MIB", "cGgsnTotalDeletedPdps"),
        ("CISCO-GGSN-MIB", "cGgsnTotalNetworkInitPdps"),
        ("CISCO-GGSN-MIB", "cGgsnTotalPppPdpsCreated"),
        ("CISCO-GGSN-MIB", "cGgsnTotalPppPdpsDeleted"),
        ("CISCO-GGSN-MIB", "cGgsnOutOfResourcePppRegenPdps"),
        ("CISCO-GGSN-MIB", "cGgsnDroppedPppRegenPdps"))
)
if mibBuilder.loadTexts:
    cGgsnStatisticsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnStatisticsGroup.setDescription("A collection of statistics on GGSN.")

cGgsnNotifMgmtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 2)
)
cGgsnNotifMgmtGroup.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnNotifEnabled"),
        ("CISCO-GGSN-MIB", "cGgsnNotifLeastSeverLevel"),
        ("CISCO-GGSN-MIB", "cGgsnGeneratedNotifs"),
        ("CISCO-GGSN-MIB", "cGgsnIgnoredAlarms"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifMaxLength"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifLatestIndex"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifType"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifSeverity"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifTimestamp"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddr"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifInfo"))
)
if mibBuilder.loadTexts:
    cGgsnNotifMgmtGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnNotifMgmtGroup.setDescription("A collection of objects related with notification management on GGSN.")

cGgsnConfigurationsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 3)
)
cGgsnConfigurationsGroup.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnDefaultIpAllocationMethod"),
        ("CISCO-GGSN-MIB", "cGgsnIdlePdpPurgeTimer"),
        ("CISCO-GGSN-MIB", "cGgsnIpDupProtectRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAggregRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAaaAuthServerGroup"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAaaAccServerGroup"),
        ("CISCO-GGSN-MIB", "cGgsnPppVirtualTemplate"),
        ("CISCO-GGSN-MIB", "cGgsnPppRegenVirtualTemplate"))
)
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroup.setDescription("A collection of objects related with configurations on GGSN. This is deprecated by cGgsnConfigurationsGroupRev1.")

cGgsnStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 5)
)
cGgsnStatusGroup.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnVersion"),
        ("CISCO-GGSN-MIB", "cGgsnActiveNetworkInitPdps"),
        ("CISCO-GGSN-MIB", "cGgsnActivePppPdps"),
        ("CISCO-GGSN-MIB", "cGgsnActivePppRegenPdps"),
        ("CISCO-GGSN-MIB", "cGgsnPendingPppRegenPdps"))
)
if mibBuilder.loadTexts:
    cGgsnStatusGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnStatusGroup.setDescription("A collection of objects representing status on GGSN.")

cGgsnConfigurationsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 6)
)
cGgsnConfigurationsGroupRev1.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnDefaultIpAllocationMethod"),
        ("CISCO-GGSN-MIB", "cGgsnIdlePdpPurgeTimer"),
        ("CISCO-GGSN-MIB", "cGgsnIpDupProtectRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAggregRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAaaAuthServerGroup"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAaaAccServerGroup"),
        ("CISCO-GGSN-MIB", "cGgsnPppVirtualTemplate"),
        ("CISCO-GGSN-MIB", "cGgsnPppRegenVirtualTemplate"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnAddrRangeRowStatus"))
)
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupRev1.setDescription("A collection of objects related with configurations on GGSN.")

cGgsnUmtsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 7)
)
cGgsnUmtsGroup.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnTftSemanticErrorPdps"),
        ("CISCO-GGSN-MIB", "cGgsnTftSyntacticErrorPdps"),
        ("CISCO-GGSN-MIB", "cGgsnPktFilterSemanticErrorPdps"),
        ("CISCO-GGSN-MIB", "cGgsnPktFilterSyntacticErrorPdps"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnAddrRangeUsage"),
        ("CISCO-GGSN-MIB", "cGgsnActiveGtpVersion0Pdps"),
        ("CISCO-GGSN-MIB", "cGgsnActiveGtpVersion1Pdps"),
        ("CISCO-GGSN-MIB", "cGgsnGtpEncapInterface"))
)
if mibBuilder.loadTexts:
    cGgsnUmtsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnUmtsGroup.setDescription("A collection of objects pertaining to GTP v1.")

cGgsnStatisticsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 8)
)
cGgsnStatisticsGroupRev1.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnSentSigMessages"),
        ("CISCO-GGSN-MIB", "cGgsnReceivedSigMessages"),
        ("CISCO-GGSN-MIB", "cGgsnUnexpectedSigMessages"),
        ("CISCO-GGSN-MIB", "cGgsnSentGPDUs"),
        ("CISCO-GGSN-MIB", "cGgsnReceivedGPDUs"),
        ("CISCO-GGSN-MIB", "cGgsnUnexpectedGPDUs"),
        ("CISCO-GGSN-MIB", "cGgsnActivationRejectedPdps"),
        ("CISCO-GGSN-MIB", "cGgsnOutOfResourcePdps"),
        ("CISCO-GGSN-MIB", "cGgsnParserErrorMessages"),
        ("CISCO-GGSN-MIB", "cGgsnTotalCreatedPdps"),
        ("CISCO-GGSN-MIB", "cGgsnTotalDeletedPdps"),
        ("CISCO-GGSN-MIB", "cGgsnTotalNetworkInitPdps"),
        ("CISCO-GGSN-MIB", "cGgsnTotalPppPdpsCreated"),
        ("CISCO-GGSN-MIB", "cGgsnTotalPppPdpsDeleted"),
        ("CISCO-GGSN-MIB", "cGgsnOutOfResourcePppRegenPdps"),
        ("CISCO-GGSN-MIB", "cGgsnDroppedPppRegenPdps"),
        ("CISCO-GGSN-MIB", "cGgsnHCSentGPDUOctets"),
        ("CISCO-GGSN-MIB", "cGgsnHCReceivedGPDUOctets"),
        ("CISCO-GGSN-MIB", "cGgsnVersionNotSupportedRejPdps"),
        ("CISCO-GGSN-MIB", "cGgsnUnkownMessageRejPdps"),
        ("CISCO-GGSN-MIB", "cGgsnMsgTooShortRejPdps"),
        ("CISCO-GGSN-MIB", "cGgsnMandIeMissingRejPdps"),
        ("CISCO-GGSN-MIB", "cGgsnMandIeIncorrectRejPdps"),
        ("CISCO-GGSN-MIB", "cGgsnOptIeInvalidRejPdps"),
        ("CISCO-GGSN-MIB", "cGgsnIeUnknownRejPdps"),
        ("CISCO-GGSN-MIB", "cGgsnIeOutOfOrderRejPdps"),
        ("CISCO-GGSN-MIB", "cGgsnIeUnexpectedRejPdps"),
        ("CISCO-GGSN-MIB", "cGgsnIeDuplicatedRejPdps"),
        ("CISCO-GGSN-MIB", "cGgsnOptIeIncorrectRejPdps"),
        ("CISCO-GGSN-MIB", "cGgsnPdpWithoutTftExistsRejPdps"),
        ("CISCO-GGSN-MIB", "cGgsnSgsnThruPutLastCollected"),
        ("CISCO-GGSN-MIB", "cGgsnSgsnUpStreamPktCnt"),
        ("CISCO-GGSN-MIB", "cGgsnSgsnUpStreamByteCnt"),
        ("CISCO-GGSN-MIB", "cGgsnSgsnDownStreamPktCnt"),
        ("CISCO-GGSN-MIB", "cGgsnSgsnDownStreamByteCnt"))
)
if mibBuilder.loadTexts:
    cGgsnStatisticsGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnStatisticsGroupRev1.setDescription("A collection of statistics on GGSN. This group is deprecated by cGgsnStatisticsGroupRev2.")

cGgsnConfigurationsGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 10)
)
cGgsnConfigurationsGroupRev2.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnDefaultIpAllocationMethod"),
        ("CISCO-GGSN-MIB", "cGgsnIdlePdpPurgeTimer"),
        ("CISCO-GGSN-MIB", "cGgsnIpDupProtectRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAggregRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAaaAuthServerGroup"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAaaAccServerGroup"),
        ("CISCO-GGSN-MIB", "cGgsnPppVirtualTemplate"),
        ("CISCO-GGSN-MIB", "cGgsnPppRegenVirtualTemplate"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnAddrRangeRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnPdfRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnPdfReconnectTimeOut"),
        ("CISCO-GGSN-MIB", "cGgsnPdfReconnectRetries"),
        ("CISCO-GGSN-MIB", "cGgsnPdfReconExpPdpDelete"),
        ("CISCO-GGSN-MIB", "cGgsnPdfReqRetryTimeOut"),
        ("CISCO-GGSN-MIB", "cGgsnPdfReqRetries"),
        ("CISCO-GGSN-MIB", "cGgsnPcscfRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnMemoryThreshold"),
        ("CISCO-GGSN-MIB", "cGgsnServiceMode"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnScope"),
        ("CISCO-GGSN-MIB", "cGgsnSessionTimeout"),
        ("CISCO-GGSN-MIB", "cGgsnThruputIntervalOne"),
        ("CISCO-GGSN-MIB", "cGgsnThruputIntervalTwo"),
        ("CISCO-GGSN-MIB", "cGgsnCompliance3GppGgsn"),
        ("CISCO-GGSN-MIB", "cGgsnCreateReqV1UpdExistPdp"),
        ("CISCO-GGSN-MIB", "cGgsnRadAttrSessTimeout"),
        ("CISCO-GGSN-MIB", "cGgsnDownlinkVerifyMsDisable"))
)
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupRev2.setDescription("A collection of objects related with configurations on GGSN. This object group is superceded by cGgsnConfigurationsGroupRev3.")

cGgsnStatusGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 11)
)
cGgsnStatusGroupRev1.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnVersion"),
        ("CISCO-GGSN-MIB", "cGgsnActiveNetworkInitPdps"),
        ("CISCO-GGSN-MIB", "cGgsnActivePppPdps"),
        ("CISCO-GGSN-MIB", "cGgsnActivePppRegenPdps"),
        ("CISCO-GGSN-MIB", "cGgsnPendingPppRegenPdps"),
        ("CISCO-GGSN-MIB", "cGgsnServiceModeStatus"))
)
if mibBuilder.loadTexts:
    cGgsnStatusGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnStatusGroupRev1.setDescription("A collection of objects representing status on GGSN.")

cGgsnNotifInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 12)
)
cGgsnNotifInfoGroup.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnPdfServerAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnPdfServerAddr"))
)
if mibBuilder.loadTexts:
    cGgsnNotifInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnNotifInfoGroup.setDescription("A collection of objects representing Notif Info on GGSN.")

cGgsnNotifInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 14)
)
cGgsnNotifInfoGroupRev1.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnPdfServerAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnPdfServerAddr"),
        ("CISCO-GGSN-MIB", "cGgsnNotifAccessPointName"),
        ("CISCO-GGSN-MIB", "cGgsnNotifPdpImsi"),
        ("CISCO-GGSN-MIB", "cGgsnGlobalErrorTypes"),
        ("CISCO-GGSN-MIB", "cGgsnAccessPointErrorTypes"),
        ("CISCO-GGSN-MIB", "cGgsnPacketDataProtoErrorTypes"))
)
if mibBuilder.loadTexts:
    cGgsnNotifInfoGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnNotifInfoGroupRev1.setDescription("A collection of objects representing Notif Info on GGSN. This object group is superceded by cGgsnNotifInfoGroupRev2.")

cGgsnNotifMgmtGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 15)
)
cGgsnNotifMgmtGroupRev1.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnNotifLeastSeverLevel"),
        ("CISCO-GGSN-MIB", "cGgsnGeneratedNotifs"),
        ("CISCO-GGSN-MIB", "cGgsnIgnoredAlarms"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifMaxLength"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifLatestIndex"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifType"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifSeverity"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifTimestamp"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddr"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifInfo"),
        ("CISCO-GGSN-MIB", "cGgsnServiceNotifEnabled"),
        ("CISCO-GGSN-MIB", "cGgsnMemoryNotifEnabled"),
        ("CISCO-GGSN-MIB", "cGgsnPdfNotifEnabled"),
        ("CISCO-GGSN-MIB", "cGgsnGlobalErrorNotifEnabled"),
        ("CISCO-GGSN-MIB", "cGgsnAccessPointNotifEnabled"),
        ("CISCO-GGSN-MIB", "cGgsnPdpNotifEnabled"))
)
if mibBuilder.loadTexts:
    cGgsnNotifMgmtGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnNotifMgmtGroupRev1.setDescription("A collection of objects related with notification management on GGSN. This object group is superceded by cGgsnNotifMgmtGroupRev2.")

cGgsnStatusGroupConfigVer = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 16)
)
cGgsnStatusGroupConfigVer.setObjects(
    ("CISCO-GGSN-MIB", "cGgsnConfigVersion")
)
if mibBuilder.loadTexts:
    cGgsnStatusGroupConfigVer.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnStatusGroupConfigVer.setDescription("A collection of objects representing config version of GGSN.")

cGgsnConfigurationsGroupR60 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 17)
)
cGgsnConfigurationsGroupR60.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnSlbMode"),
        ("CISCO-GGSN-MIB", "cGgsnSlbNotif"),
        ("CISCO-GGSN-MIB", "cGgsnSlbVserRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnSlbVserNextHopAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnSlbVserNextHopAddress"),
        ("CISCO-GGSN-MIB", "cGgsnSlbVserVrfName"))
)
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupR60.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupR60.setDescription("A collection of objects representing configurations on GGSN. This group is deprecated by cGgsnConfigurationsGroupR60Rev1.")

cGgsnStatisticsGroupR60 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 18)
)
cGgsnStatisticsGroupR60.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnTotalMessages"),
        ("CISCO-GGSN-MIB", "cGgsnContextSetupMessages"),
        ("CISCO-GGSN-MIB", "cGgsnContextModifyMessages"),
        ("CISCO-GGSN-MIB", "cGgsnContextRemoveMessages"),
        ("CISCO-GGSN-MIB", "cGgsnPathSetupMessages"),
        ("CISCO-GGSN-MIB", "cGgsnPathModifyMessages"),
        ("CISCO-GGSN-MIB", "cGgsnPathRemoveMessages"),
        ("CISCO-GGSN-MIB", "cGgsnCGFReadyMessages"),
        ("CISCO-GGSN-MIB", "cGgsnCGFModifyMessages"),
        ("CISCO-GGSN-MIB", "cGgsnCGFRemoveMessages"),
        ("CISCO-GGSN-MIB", "cGgsnInternalStateMsgs"),
        ("CISCO-GGSN-MIB", "cGgsnSlbCacFailures"),
        ("CISCO-GGSN-MIB", "cGgsnSlbSessionFailures"))
)
if mibBuilder.loadTexts:
    cGgsnStatisticsGroupR60.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnStatisticsGroupR60.setDescription("A collection of objects related with statistics.")

cGgsnStatusGroupR60 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 19)
)
cGgsnStatusGroupR60.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnPrepaidPDPs"),
        ("CISCO-GGSN-MIB", "cGgsnPostpaidPDPs"))
)
if mibBuilder.loadTexts:
    cGgsnStatusGroupR60.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnStatusGroupR60.setDescription("A collection of objects related to gtp status.")

cGgsnNotifInfoGroupR60 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 20)
)
cGgsnNotifInfoGroupR60.setObjects(
    ("CISCO-GGSN-MIB", "cGgsnNotifPdpMsisdn")
)
if mibBuilder.loadTexts:
    cGgsnNotifInfoGroupR60.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnNotifInfoGroupR60.setDescription("A collection of objects representing the Notif info on GGSN.")

cGgsnConfigurationsGroupR60Rev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 21)
)
cGgsnConfigurationsGroupR60Rev1.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnSlbMode"),
        ("CISCO-GGSN-MIB", "cGgsnSlbVserRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnSlbVserNextHopAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnSlbVserNextHopAddress"),
        ("CISCO-GGSN-MIB", "cGgsnSlbVserVrfName"),
        ("CISCO-GGSN-MIB", "cGgsnSlbNotifyCacFailure"),
        ("CISCO-GGSN-MIB", "cGgsnSlbNotifySessionDeletion"))
)
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupR60Rev1.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupR60Rev1.setDescription("A collection of objects representing configurations on GGSN.")

cGgsnStatisticsGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 22)
)
cGgsnStatisticsGroupRev2.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnSentSigMessages"),
        ("CISCO-GGSN-MIB", "cGgsnReceivedSigMessages"),
        ("CISCO-GGSN-MIB", "cGgsnUnexpectedSigMessages"),
        ("CISCO-GGSN-MIB", "cGgsnSentGPDUs"),
        ("CISCO-GGSN-MIB", "cGgsnReceivedGPDUs"),
        ("CISCO-GGSN-MIB", "cGgsnUnexpectedGPDUs"),
        ("CISCO-GGSN-MIB", "cGgsnActivationRejectedPdps"),
        ("CISCO-GGSN-MIB", "cGgsnOutOfResourcePdps"),
        ("CISCO-GGSN-MIB", "cGgsnParserErrorMessages"),
        ("CISCO-GGSN-MIB", "cGgsnTotalCreatedPdps"),
        ("CISCO-GGSN-MIB", "cGgsnTotalDeletedPdps"),
        ("CISCO-GGSN-MIB", "cGgsnTotalNetworkInitPdps"),
        ("CISCO-GGSN-MIB", "cGgsnTotalPppPdpsCreated"),
        ("CISCO-GGSN-MIB", "cGgsnTotalPppPdpsDeleted"),
        ("CISCO-GGSN-MIB", "cGgsnOutOfResourcePppRegenPdps"),
        ("CISCO-GGSN-MIB", "cGgsnDroppedPppRegenPdps"),
        ("CISCO-GGSN-MIB", "cGgsnHCSentGPDUOctets"),
        ("CISCO-GGSN-MIB", "cGgsnHCReceivedGPDUOctets"),
        ("CISCO-GGSN-MIB", "cGgsnSgsnThruPutLastCollected"),
        ("CISCO-GGSN-MIB", "cGgsnSgsnUpStreamPktCnt"),
        ("CISCO-GGSN-MIB", "cGgsnSgsnUpStreamByteCnt"),
        ("CISCO-GGSN-MIB", "cGgsnSgsnDownStreamPktCnt"),
        ("CISCO-GGSN-MIB", "cGgsnSgsnDownStreamByteCnt"),
        ("CISCO-GGSN-MIB", "cGgsnTotalCreatedIpv6Pdps"),
        ("CISCO-GGSN-MIB", "cGgsnTotalDeletedIpv6Pdps"),
        ("CISCO-GGSN-MIB", "cGgsnTotalRejectedIpv6Pdps"),
        ("CISCO-GGSN-MIB", "cGgsnSentIpv6SigMessages"),
        ("CISCO-GGSN-MIB", "cGgsnReceivedIpv6SigMessages"),
        ("CISCO-GGSN-MIB", "cGgsnSentIpv6PDUs"),
        ("CISCO-GGSN-MIB", "cGgsnReceivedIpv6PDUs"),
        ("CISCO-GGSN-MIB", "cGgsnSentIpv6PDUOctets"),
        ("CISCO-GGSN-MIB", "cGgsnReceivedIpv6PDUOctets"),
        ("CISCO-GGSN-MIB", "cGgsnVersionNotSupportedMsgs"),
        ("CISCO-GGSN-MIB", "cGgsnUnkownGtpMsgs"),
        ("CISCO-GGSN-MIB", "cGgsnTooShortMsgs"),
        ("CISCO-GGSN-MIB", "cGgsnMandIeMissingMsgs"),
        ("CISCO-GGSN-MIB", "cGgsnMandIeIncorrectMsgs"),
        ("CISCO-GGSN-MIB", "cGgsnOptIeInvalidMsgs"),
        ("CISCO-GGSN-MIB", "cGgsnIeUnknownMsgs"),
        ("CISCO-GGSN-MIB", "cGgsnIeOutOfOrderMsgs"),
        ("CISCO-GGSN-MIB", "cGgsnIeUnexpectedMsgs"),
        ("CISCO-GGSN-MIB", "cGgsnIeDuplicatedMsgs"),
        ("CISCO-GGSN-MIB", "cGgsnOptIeIncorrectMsgs"),
        ("CISCO-GGSN-MIB", "cGgsnPdpWithoutTftExistsPdps"))
)
if mibBuilder.loadTexts:
    cGgsnStatisticsGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnStatisticsGroupRev2.setDescription("A collection of objects related with statistics.")

cGgsnStatusGroupR70 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 23)
)
cGgsnStatusGroupR70.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnActivatedIpv6Gtpv0Pdp"),
        ("CISCO-GGSN-MIB", "cGgsnActivatedIpv6Gtpv1Pdp"),
        ("CISCO-GGSN-MIB", "cGgsnActivatedIpv6Ms"))
)
if mibBuilder.loadTexts:
    cGgsnStatusGroupR70.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnStatusGroupR70.setDescription("A collection of objects related with status.")

cGgsnConfigurationsGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 24)
)
cGgsnConfigurationsGroupRev3.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnDefaultIpAllocationMethod"),
        ("CISCO-GGSN-MIB", "cGgsnIdlePdpPurgeTimer"),
        ("CISCO-GGSN-MIB", "cGgsnIpDupProtectRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAggregRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAaaAuthServerGroup"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAaaAccServerGroup"),
        ("CISCO-GGSN-MIB", "cGgsnPppVirtualTemplate"),
        ("CISCO-GGSN-MIB", "cGgsnPppRegenVirtualTemplate"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnAddrRangeRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnPcscfRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnMemoryThreshold"),
        ("CISCO-GGSN-MIB", "cGgsnServiceMode"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnScope"),
        ("CISCO-GGSN-MIB", "cGgsnSessionTimeout"),
        ("CISCO-GGSN-MIB", "cGgsnThruputIntervalOne"),
        ("CISCO-GGSN-MIB", "cGgsnThruputIntervalTwo"),
        ("CISCO-GGSN-MIB", "cGgsnCompliance3GppGgsn"),
        ("CISCO-GGSN-MIB", "cGgsnRadAttrSessTimeout"),
        ("CISCO-GGSN-MIB", "cGgsnDownlinkVerifyMsDisable"))
)
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupRev3.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupRev3.setDescription("A collection of objects related with configurations on GGSN. This is deprecated by cGgsnConfigurationsGroupRev4.")

cGgsnNotifMgmtGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 25)
)
cGgsnNotifMgmtGroupRev2.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnNotifLeastSeverLevel"),
        ("CISCO-GGSN-MIB", "cGgsnGeneratedNotifs"),
        ("CISCO-GGSN-MIB", "cGgsnIgnoredAlarms"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifMaxLength"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifLatestIndex"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifType"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifSeverity"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifTimestamp"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddr"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifInfo"),
        ("CISCO-GGSN-MIB", "cGgsnServiceNotifEnabled"),
        ("CISCO-GGSN-MIB", "cGgsnMemoryNotifEnabled"),
        ("CISCO-GGSN-MIB", "cGgsnGlobalErrorNotifEnabled"),
        ("CISCO-GGSN-MIB", "cGgsnAccessPointNotifEnabled"),
        ("CISCO-GGSN-MIB", "cGgsnPdpNotifEnabled"))
)
if mibBuilder.loadTexts:
    cGgsnNotifMgmtGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnNotifMgmtGroupRev2.setDescription("A collection of objects related with notification management on GGSN.")

cGgsnNotifInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 27)
)
cGgsnNotifInfoGroupRev2.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnNotifAccessPointName"),
        ("CISCO-GGSN-MIB", "cGgsnNotifPdpImsi"),
        ("CISCO-GGSN-MIB", "cGgsnGlobalErrorTypes"),
        ("CISCO-GGSN-MIB", "cGgsnAccessPointErrorTypes"),
        ("CISCO-GGSN-MIB", "cGgsnPacketDataProtoErrorTypes"))
)
if mibBuilder.loadTexts:
    cGgsnNotifInfoGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnNotifInfoGroupRev2.setDescription("A collection of objects representing Notif Info on GGSN.")

cGgsnConfigurationsGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 28)
)
cGgsnConfigurationsGroupRev4.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnDefaultIpAllocationMethod"),
        ("CISCO-GGSN-MIB", "cGgsnIdlePdpPurgeTimer"),
        ("CISCO-GGSN-MIB", "cGgsnIpDupProtectRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAggregRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAaaAuthServerGroup"),
        ("CISCO-GGSN-MIB", "cGgsnDefaultAaaAccServerGroup"),
        ("CISCO-GGSN-MIB", "cGgsnPppVirtualTemplate"),
        ("CISCO-GGSN-MIB", "cGgsnPppRegenVirtualTemplate"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnAddrRangeRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnPcscfRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnMemoryThreshold"),
        ("CISCO-GGSN-MIB", "cGgsnServiceMode"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnRowStatus"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnScope"),
        ("CISCO-GGSN-MIB", "cGgsnSessionTimeout"),
        ("CISCO-GGSN-MIB", "cGgsnThruputIntervalOne"),
        ("CISCO-GGSN-MIB", "cGgsnThruputIntervalTwo"),
        ("CISCO-GGSN-MIB", "cGgsnRadAttrSessTimeout"),
        ("CISCO-GGSN-MIB", "cGgsnDownlinkVerifyMsDisable"))
)
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupRev4.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupRev4.setDescription("A collection of objects related with configurations on GGSN.")

cGgsnStatusGroupR90 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 29)
)
cGgsnStatusGroupR90.setObjects(
    ("CISCO-GGSN-MIB", "cGgsnGtpEncapsuInterface")
)
if mibBuilder.loadTexts:
    cGgsnStatusGroupR90.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnStatusGroupR90.setDescription("A collection of objects which maintains the mapping between CGSN interfaces and gtp encapsulated interfaces.")

cGgsnConfigurationsGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 30)
)
cGgsnConfigurationsGroupSup1.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnMsExcludeRangeStartIpv6Prefixlen"),
        ("CISCO-GGSN-MIB", "cGgsnMsExcludeRangeEndIpv6Prefixlen"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnAddrRangeFirstIpv6Prefixlen"),
        ("CISCO-GGSN-MIB", "cGgsnPlmnAddrRangeLastIpv6Prefixlen"))
)
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnConfigurationsGroupSup1.setDescription("This group is supplementary to cGgsnConfigurationsGroupRev4.")


# Notification objects

cGgsnNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 2, 0, 1)
)
cGgsnNotification.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnHistNotifType"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifSeverity"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifTimestamp"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddr"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifInfo"))
)
if mibBuilder.loadTexts:
    cGgsnNotification.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnNotification.setDescription("This notification indicates the occurrence of a GGSN related alarm. If and when additional useful information is available for specific types of alarms, then that information may be appended to the end of the notification in additional varbinds.")

cGgsnInServiceNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 2, 0, 2)
)
if mibBuilder.loadTexts:
    cGgsnInServiceNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnInServiceNotif.setDescription("A notification of this type is generated when GGSN is placed in inService mode which is specified by cGgsnServiceModeStatus.")

cGgsnMaintenanceNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 2, 0, 3)
)
if mibBuilder.loadTexts:
    cGgsnMaintenanceNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnMaintenanceNotif.setDescription("A notification of this type is generated when GGSN is placed in maintenance mode which is specified by cGgsnServiceModeStatus.")

cGgsnMemThresholdReachedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 2, 0, 4)
)
if mibBuilder.loadTexts:
    cGgsnMemThresholdReachedNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnMemThresholdReachedNotif.setDescription("A notification of this type is generated when GGSN reaches the memory threshold value specified by cGgsnMemoryThreshold.")

cGgsnMemThresholdClearedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 2, 0, 5)
)
if mibBuilder.loadTexts:
    cGgsnMemThresholdClearedNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnMemThresholdClearedNotif.setDescription("A notification of this type is generated when GGSN retains the memory and falls below threshold value speficied by cGgsnMemoryThreshold.")

cGgsnPdfStateUpNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 2, 0, 6)
)
cGgsnPdfStateUpNotif.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnPdfServerAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnPdfServerAddr"))
)
if mibBuilder.loadTexts:
    cGgsnPdfStateUpNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnPdfStateUpNotif.setDescription("A notification of this type is generated when PDF connection comes UP.")

cGgsnPdfStateDownNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 2, 0, 7)
)
cGgsnPdfStateDownNotif.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnPdfServerAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnPdfServerAddr"))
)
if mibBuilder.loadTexts:
    cGgsnPdfStateDownNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnPdfStateDownNotif.setDescription("A notification of this type is generated when PDF connection goes DOWN.")

cGgsnGlobalErrorNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 2, 0, 8)
)
cGgsnGlobalErrorNotif.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnGlobalErrorTypes"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifSeverity"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifTimestamp"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddr"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifInfo"))
)
if mibBuilder.loadTexts:
    cGgsnGlobalErrorNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnGlobalErrorNotif.setDescription("This notification indicates the occurrence of a GGSN related alarm.")

cGgsnAccessPointNameNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 2, 0, 9)
)
cGgsnAccessPointNameNotif.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnAccessPointErrorTypes"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifSeverity"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifTimestamp"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddr"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifInfo"),
        ("CISCO-GGSN-MIB", "cGgsnNotifAccessPointName"))
)
if mibBuilder.loadTexts:
    cGgsnAccessPointNameNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnAccessPointNameNotif.setDescription("This notification indicates the occurrence of a APN related alarm.")

cGgsnPacketDataProtocolNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 2, 0, 10)
)
cGgsnPacketDataProtocolNotif.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnPacketDataProtoErrorTypes"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifSeverity"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifTimestamp"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddrType"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifGgsnIpAddr"),
        ("CISCO-GGSN-MIB", "cGgsnHistNotifInfo"),
        ("CISCO-GGSN-MIB", "cGgsnNotifPdpImsi"),
        ("CISCO-GGSN-MIB", "cGgsnNotifPdpMsisdn"),
        ("CISCO-GGSN-MIB", "cGgsnNotifAccessPointName"))
)
if mibBuilder.loadTexts:
    cGgsnPacketDataProtocolNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnPacketDataProtocolNotif.setDescription("This notification indicates the occurrence of a User related alarm.")


# Notifications groups

cGgsnNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 4)
)
cGgsnNotifGroup.setObjects(
    ("CISCO-GGSN-MIB", "cGgsnNotification")
)
if mibBuilder.loadTexts:
    cGgsnNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnNotifGroup.setDescription("A collection of notifications.")

cGgsnNotifGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 9)
)
cGgsnNotifGroupRev1.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnNotification"),
        ("CISCO-GGSN-MIB", "cGgsnInServiceNotif"),
        ("CISCO-GGSN-MIB", "cGgsnMaintenanceNotif"),
        ("CISCO-GGSN-MIB", "cGgsnMemThresholdReachedNotif"),
        ("CISCO-GGSN-MIB", "cGgsnMemThresholdClearedNotif"),
        ("CISCO-GGSN-MIB", "cGgsnPdfStateUpNotif"),
        ("CISCO-GGSN-MIB", "cGgsnPdfStateDownNotif"))
)
if mibBuilder.loadTexts:
    cGgsnNotifGroupRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnNotifGroupRev1.setDescription("A collection of notifications.")

cGgsnNotifGroupRev2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 13)
)
cGgsnNotifGroupRev2.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnInServiceNotif"),
        ("CISCO-GGSN-MIB", "cGgsnMaintenanceNotif"),
        ("CISCO-GGSN-MIB", "cGgsnMemThresholdReachedNotif"),
        ("CISCO-GGSN-MIB", "cGgsnMemThresholdClearedNotif"),
        ("CISCO-GGSN-MIB", "cGgsnPdfStateUpNotif"),
        ("CISCO-GGSN-MIB", "cGgsnPdfStateDownNotif"),
        ("CISCO-GGSN-MIB", "cGgsnGlobalErrorNotif"),
        ("CISCO-GGSN-MIB", "cGgsnAccessPointNameNotif"),
        ("CISCO-GGSN-MIB", "cGgsnPacketDataProtocolNotif"))
)
if mibBuilder.loadTexts:
    cGgsnNotifGroupRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnNotifGroupRev2.setDescription("A collection of notifications. This object group is superceded by cGgsnNotifGroupRev3.")

cGgsnNotifGroupRev3 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 2, 26)
)
cGgsnNotifGroupRev3.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnInServiceNotif"),
        ("CISCO-GGSN-MIB", "cGgsnMaintenanceNotif"),
        ("CISCO-GGSN-MIB", "cGgsnMemThresholdReachedNotif"),
        ("CISCO-GGSN-MIB", "cGgsnMemThresholdClearedNotif"),
        ("CISCO-GGSN-MIB", "cGgsnGlobalErrorNotif"),
        ("CISCO-GGSN-MIB", "cGgsnAccessPointNameNotif"),
        ("CISCO-GGSN-MIB", "cGgsnPacketDataProtocolNotif"))
)
if mibBuilder.loadTexts:
    cGgsnNotifGroupRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnNotifGroupRev3.setDescription("A collection of notifications.")


# Agent capabilities


# Module compliance

cGgsnMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 1, 1)
)
cGgsnMIBCompliance.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnStatisticsGroup"),
        ("CISCO-GGSN-MIB", "cGgsnNotifMgmtGroup"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroup"),
        ("CISCO-GGSN-MIB", "cGgsnNotifGroup"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroup"))
)
if mibBuilder.loadTexts:
    cGgsnMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cGgsnMIBCompliance.setDescription("The compliance statements for entities which implement the CISCO GGSN MIB. This is deprecated by cGgsnMIBComplianceRev1.")

cGgsnMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 1, 2)
)
cGgsnMIBComplianceRev1.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnStatisticsGroup"),
        ("CISCO-GGSN-MIB", "cGgsnNotifMgmtGroup"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifGroup"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroup"),
        ("CISCO-GGSN-MIB", "cGgsnUmtsGroup"))
)
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev1.setDescription("The compliance statements for entities which implement the CISCO GGSN MIB. This is deprecated by cGgsnMIBComplianceRev2")

cGgsnMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 1, 3)
)
cGgsnMIBComplianceRev2.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnStatisticsGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifMgmtGroup"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnNotifGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroup"),
        ("CISCO-GGSN-MIB", "cGgsnUmtsGroup"))
)
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev2.setDescription("The compliance statements for entities which implement the CISCO GGSN MIB.")

cGgsnMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 1, 4)
)
cGgsnMIBComplianceRev3.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnStatisticsGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifMgmtGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnNotifGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnUmtsGroup"))
)
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev3.setDescription("The compliance statements for entities which implement the CISCO GGSN MIB. This is deprecated by cGgsnMIBComplianceRev4.")

cGgsnMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 1, 5)
)
cGgsnMIBComplianceRev4.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnStatisticsGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifMgmtGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnNotifGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupConfigVer"),
        ("CISCO-GGSN-MIB", "cGgsnUmtsGroup"))
)
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev4.setDescription("The compliance statements for entities which implement the CISCO GGSN MIB. This is deprecated by cGgsnMIBComplianceRev5.")

cGgsnMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 1, 6)
)
cGgsnMIBComplianceRev5.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnStatisticsGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifMgmtGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnNotifGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupConfigVer"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnStatisticsGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnUmtsGroup"))
)
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev5.setDescription("The compliance statements for entities which implement the CISCO GGSN MIB. This is deprecated by cGgsnMIBComplianceRev6.")

cGgsnMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 1, 7)
)
cGgsnMIBComplianceRev6.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnStatisticsGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifMgmtGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnNotifGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupConfigVer"),
        ("CISCO-GGSN-MIB", "cGgsnStatisticsGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupR60Rev1"),
        ("CISCO-GGSN-MIB", "cGgsnUmtsGroup"))
)
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev6.setDescription("The compliance statements for entities which implement the CISCO GGSN MIB.")

cGgsnMIBComplianceRev7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 1, 8)
)
cGgsnMIBComplianceRev7.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnStatisticsGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnNotifMgmtGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupRev3"),
        ("CISCO-GGSN-MIB", "cGgsnNotifGroupRev3"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupConfigVer"),
        ("CISCO-GGSN-MIB", "cGgsnStatisticsGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupR60Rev1"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupR70"),
        ("CISCO-GGSN-MIB", "cGgsnUmtsGroup"))
)
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev7.setDescription("The compliance statements for entities which implement the CISCO GGSN MIB. This is deprecated by cGgsnMIBComplianceRev8.")

cGgsnMIBComplianceRev8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 1, 9)
)
cGgsnMIBComplianceRev8.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnStatisticsGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnNotifMgmtGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupRev4"),
        ("CISCO-GGSN-MIB", "cGgsnNotifGroupRev3"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupConfigVer"),
        ("CISCO-GGSN-MIB", "cGgsnStatisticsGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupR60Rev1"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupR70"))
)
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev8.setDescription("The compliance statements for entities which implement the CISCO GGSN MIB.This is deprecated by cGgsnMIBComplianceRev9.")

cGgsnMIBComplianceRev9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 1, 10)
)
cGgsnMIBComplianceRev9.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnStatisticsGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnNotifMgmtGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupRev4"),
        ("CISCO-GGSN-MIB", "cGgsnNotifGroupRev3"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupConfigVer"),
        ("CISCO-GGSN-MIB", "cGgsnStatisticsGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupR60Rev1"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupR70"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupR90"),
        ("CISCO-GGSN-MIB", "cGgsnUmtsGroup"))
)
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev9.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev9.setDescription("The compliance statements for entities which implement the CISCO GGSN MIB.This is deprecated by cGgsnMIBComplianceRev10.")

cGgsnMIBComplianceRev10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 240, 3, 1, 11)
)
cGgsnMIBComplianceRev10.setObjects(
      *(("CISCO-GGSN-MIB", "cGgsnStatisticsGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnNotifMgmtGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupRev4"),
        ("CISCO-GGSN-MIB", "cGgsnNotifGroupRev3"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupRev1"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupRev2"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupConfigVer"),
        ("CISCO-GGSN-MIB", "cGgsnStatisticsGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnNotifInfoGroupR60"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupR60Rev1"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupR70"),
        ("CISCO-GGSN-MIB", "cGgsnStatusGroupR90"),
        ("CISCO-GGSN-MIB", "cGgsnConfigurationsGroupSup1"),
        ("CISCO-GGSN-MIB", "cGgsnUmtsGroup"))
)
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev10.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnMIBComplianceRev10.setDescription("The compliance statements for entities which implement the CISCO GGSN MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GGSN-MIB",
    **{"cGgsnMIB": cGgsnMIB,
       "cGgsnMIBObjects": cGgsnMIBObjects,
       "cGgsnStatistics": cGgsnStatistics,
       "cGgsnSentSigMessages": cGgsnSentSigMessages,
       "cGgsnReceivedSigMessages": cGgsnReceivedSigMessages,
       "cGgsnUnexpectedSigMessages": cGgsnUnexpectedSigMessages,
       "cGgsnSentGPDUs": cGgsnSentGPDUs,
       "cGgsnReceivedGPDUs": cGgsnReceivedGPDUs,
       "cGgsnSentGPDUOctets": cGgsnSentGPDUOctets,
       "cGgsnReceivedGPDUOctets": cGgsnReceivedGPDUOctets,
       "cGgsnUnexpectedGPDUs": cGgsnUnexpectedGPDUs,
       "cGgsnActivationRejectedPdps": cGgsnActivationRejectedPdps,
       "cGgsnOutOfResourcePdps": cGgsnOutOfResourcePdps,
       "cGgsnParserErrorMessages": cGgsnParserErrorMessages,
       "cGgsnTotalCreatedPdps": cGgsnTotalCreatedPdps,
       "cGgsnTotalDeletedPdps": cGgsnTotalDeletedPdps,
       "cGgsnTotalNetworkInitPdps": cGgsnTotalNetworkInitPdps,
       "cGgsnTotalPppPdpsCreated": cGgsnTotalPppPdpsCreated,
       "cGgsnTotalPppPdpsDeleted": cGgsnTotalPppPdpsDeleted,
       "cGgsnOutOfResourcePppRegenPdps": cGgsnOutOfResourcePppRegenPdps,
       "cGgsnDroppedPppRegenPdps": cGgsnDroppedPppRegenPdps,
       "cGgsnTftSemanticErrorPdps": cGgsnTftSemanticErrorPdps,
       "cGgsnTftSyntacticErrorPdps": cGgsnTftSyntacticErrorPdps,
       "cGgsnPktFilterSemanticErrorPdps": cGgsnPktFilterSemanticErrorPdps,
       "cGgsnPktFilterSyntacticErrorPdps": cGgsnPktFilterSyntacticErrorPdps,
       "cGgsnHCSentGPDUOctets": cGgsnHCSentGPDUOctets,
       "cGgsnHCReceivedGPDUOctets": cGgsnHCReceivedGPDUOctets,
       "cGgsnPdpsRejStatistics": cGgsnPdpsRejStatistics,
       "cGgsnVersionNotSupportedRejPdps": cGgsnVersionNotSupportedRejPdps,
       "cGgsnUnkownMessageRejPdps": cGgsnUnkownMessageRejPdps,
       "cGgsnMsgTooShortRejPdps": cGgsnMsgTooShortRejPdps,
       "cGgsnMandIeMissingRejPdps": cGgsnMandIeMissingRejPdps,
       "cGgsnMandIeIncorrectRejPdps": cGgsnMandIeIncorrectRejPdps,
       "cGgsnOptIeInvalidRejPdps": cGgsnOptIeInvalidRejPdps,
       "cGgsnIeUnknownRejPdps": cGgsnIeUnknownRejPdps,
       "cGgsnIeOutOfOrderRejPdps": cGgsnIeOutOfOrderRejPdps,
       "cGgsnIeUnexpectedRejPdps": cGgsnIeUnexpectedRejPdps,
       "cGgsnIeDuplicatedRejPdps": cGgsnIeDuplicatedRejPdps,
       "cGgsnOptIeIncorrectRejPdps": cGgsnOptIeIncorrectRejPdps,
       "cGgsnPdpWithoutTftExistsRejPdps": cGgsnPdpWithoutTftExistsRejPdps,
       "cGgsnSgsnStatTable": cGgsnSgsnStatTable,
       "cGgsnSgsnStatEntry": cGgsnSgsnStatEntry,
       "cGgsnSgsnThruPutInterval": cGgsnSgsnThruPutInterval,
       "cGgsnSgsnThruPutLastCollected": cGgsnSgsnThruPutLastCollected,
       "cGgsnSgsnUpStreamPktCnt": cGgsnSgsnUpStreamPktCnt,
       "cGgsnSgsnUpStreamByteCnt": cGgsnSgsnUpStreamByteCnt,
       "cGgsnSgsnDownStreamPktCnt": cGgsnSgsnDownStreamPktCnt,
       "cGgsnSgsnDownStreamByteCnt": cGgsnSgsnDownStreamByteCnt,
       "cGgsnRedundancyStatistics": cGgsnRedundancyStatistics,
       "cGgsnTotalMessages": cGgsnTotalMessages,
       "cGgsnContextSetupMessages": cGgsnContextSetupMessages,
       "cGgsnContextModifyMessages": cGgsnContextModifyMessages,
       "cGgsnContextRemoveMessages": cGgsnContextRemoveMessages,
       "cGgsnPathSetupMessages": cGgsnPathSetupMessages,
       "cGgsnPathModifyMessages": cGgsnPathModifyMessages,
       "cGgsnPathRemoveMessages": cGgsnPathRemoveMessages,
       "cGgsnCGFReadyMessages": cGgsnCGFReadyMessages,
       "cGgsnCGFModifyMessages": cGgsnCGFModifyMessages,
       "cGgsnCGFRemoveMessages": cGgsnCGFRemoveMessages,
       "cGgsnInternalStateMsgs": cGgsnInternalStateMsgs,
       "cGgsnSlbCacFailures": cGgsnSlbCacFailures,
       "cGgsnSlbSessionFailures": cGgsnSlbSessionFailures,
       "cGgsnTotalCreatedIpv6Pdps": cGgsnTotalCreatedIpv6Pdps,
       "cGgsnTotalDeletedIpv6Pdps": cGgsnTotalDeletedIpv6Pdps,
       "cGgsnTotalRejectedIpv6Pdps": cGgsnTotalRejectedIpv6Pdps,
       "cGgsnSentIpv6SigMessages": cGgsnSentIpv6SigMessages,
       "cGgsnReceivedIpv6SigMessages": cGgsnReceivedIpv6SigMessages,
       "cGgsnSentIpv6PDUs": cGgsnSentIpv6PDUs,
       "cGgsnReceivedIpv6PDUs": cGgsnReceivedIpv6PDUs,
       "cGgsnSentIpv6PDUOctets": cGgsnSentIpv6PDUOctets,
       "cGgsnReceivedIpv6PDUOctets": cGgsnReceivedIpv6PDUOctets,
       "cGgsnVersionNotSupportedMsgs": cGgsnVersionNotSupportedMsgs,
       "cGgsnUnkownGtpMsgs": cGgsnUnkownGtpMsgs,
       "cGgsnTooShortMsgs": cGgsnTooShortMsgs,
       "cGgsnMandIeMissingMsgs": cGgsnMandIeMissingMsgs,
       "cGgsnMandIeIncorrectMsgs": cGgsnMandIeIncorrectMsgs,
       "cGgsnOptIeInvalidMsgs": cGgsnOptIeInvalidMsgs,
       "cGgsnIeUnknownMsgs": cGgsnIeUnknownMsgs,
       "cGgsnIeOutOfOrderMsgs": cGgsnIeOutOfOrderMsgs,
       "cGgsnIeUnexpectedMsgs": cGgsnIeUnexpectedMsgs,
       "cGgsnIeDuplicatedMsgs": cGgsnIeDuplicatedMsgs,
       "cGgsnOptIeIncorrectMsgs": cGgsnOptIeIncorrectMsgs,
       "cGgsnPdpWithoutTftExistsPdps": cGgsnPdpWithoutTftExistsPdps,
       "cGgsnNotifMgmt": cGgsnNotifMgmt,
       "cGgsnNotifEnabled": cGgsnNotifEnabled,
       "cGgsnNotifLeastSeverLevel": cGgsnNotifLeastSeverLevel,
       "cGgsnGeneratedNotifs": cGgsnGeneratedNotifs,
       "cGgsnIgnoredAlarms": cGgsnIgnoredAlarms,
       "cGgsnHistNotifMaxLength": cGgsnHistNotifMaxLength,
       "cGgsnHistNotifLatestIndex": cGgsnHistNotifLatestIndex,
       "cGgsnHistNotifTable": cGgsnHistNotifTable,
       "cGgsnHistNotifEntry": cGgsnHistNotifEntry,
       "cGgsnHistNotifIndex": cGgsnHistNotifIndex,
       "cGgsnHistNotifType": cGgsnHistNotifType,
       "cGgsnHistNotifSeverity": cGgsnHistNotifSeverity,
       "cGgsnHistNotifTimestamp": cGgsnHistNotifTimestamp,
       "cGgsnHistNotifGgsnIpAddrType": cGgsnHistNotifGgsnIpAddrType,
       "cGgsnHistNotifGgsnIpAddr": cGgsnHistNotifGgsnIpAddr,
       "cGgsnHistNotifInfo": cGgsnHistNotifInfo,
       "cGgsnServiceNotifEnabled": cGgsnServiceNotifEnabled,
       "cGgsnMemoryNotifEnabled": cGgsnMemoryNotifEnabled,
       "cGgsnPdfNotifEnabled": cGgsnPdfNotifEnabled,
       "cGgsnGlobalErrorNotifEnabled": cGgsnGlobalErrorNotifEnabled,
       "cGgsnAccessPointNotifEnabled": cGgsnAccessPointNotifEnabled,
       "cGgsnPdpNotifEnabled": cGgsnPdpNotifEnabled,
       "cGgsnConfigurations": cGgsnConfigurations,
       "cGgsnDefaultIpAllocationMethod": cGgsnDefaultIpAllocationMethod,
       "cGgsnIdlePdpPurgeTimer": cGgsnIdlePdpPurgeTimer,
       "cGgsnIpDupProtectTable": cGgsnIpDupProtectTable,
       "cGgsnIpDupProtectEntry": cGgsnIpDupProtectEntry,
       "cGgsnMsExcludeRangeStartIpType": cGgsnMsExcludeRangeStartIpType,
       "cGgsnMsExcludeRangeStartIp": cGgsnMsExcludeRangeStartIp,
       "cGgsnMsExcludeRangeEndIpType": cGgsnMsExcludeRangeEndIpType,
       "cGgsnMsExcludeRangeEndIp": cGgsnMsExcludeRangeEndIp,
       "cGgsnIpDupProtectRowStatus": cGgsnIpDupProtectRowStatus,
       "cGgsnMsExcludeRangeStartIpv6Prefixlen": cGgsnMsExcludeRangeStartIpv6Prefixlen,
       "cGgsnMsExcludeRangeEndIpv6Prefixlen": cGgsnMsExcludeRangeEndIpv6Prefixlen,
       "cGgsnDefaultAggregTable": cGgsnDefaultAggregTable,
       "cGgsnDefaultAggregEntry": cGgsnDefaultAggregEntry,
       "cGgsnDefaultAggregIpAddrType": cGgsnDefaultAggregIpAddrType,
       "cGgsnDefaultAggregIpAddr": cGgsnDefaultAggregIpAddr,
       "cGgsnDefaultAggregIpMask": cGgsnDefaultAggregIpMask,
       "cGgsnDefaultAggregRowStatus": cGgsnDefaultAggregRowStatus,
       "cGgsnDefaultAaaAuthServerGroup": cGgsnDefaultAaaAuthServerGroup,
       "cGgsnDefaultAaaAccServerGroup": cGgsnDefaultAaaAccServerGroup,
       "cGgsnPppVirtualTemplate": cGgsnPppVirtualTemplate,
       "cGgsnPppRegenVirtualTemplate": cGgsnPppRegenVirtualTemplate,
       "cGgsnPlmnIpAddrRangeTable": cGgsnPlmnIpAddrRangeTable,
       "cGgsnPlmnIpAddrRangeEntry": cGgsnPlmnIpAddrRangeEntry,
       "cGgsnPlmnAddrRangeIpAddrType": cGgsnPlmnAddrRangeIpAddrType,
       "cGgsnPlmnAddrRangeFirstIp": cGgsnPlmnAddrRangeFirstIp,
       "cGgsnPlmnAddrRangeLastIp": cGgsnPlmnAddrRangeLastIp,
       "cGgsnPlmnAddrRangeRowStatus": cGgsnPlmnAddrRangeRowStatus,
       "cGgsnPlmnAddrRangeUsage": cGgsnPlmnAddrRangeUsage,
       "cGgsnPlmnAddrRangeFirstIpv6Prefixlen": cGgsnPlmnAddrRangeFirstIpv6Prefixlen,
       "cGgsnPlmnAddrRangeLastIpv6Prefixlen": cGgsnPlmnAddrRangeLastIpv6Prefixlen,
       "cGgsnImsConfigurations": cGgsnImsConfigurations,
       "cGgsnPdfTable": cGgsnPdfTable,
       "cGgsnPdfEntry": cGgsnPdfEntry,
       "cGgsnPdfGroupName": cGgsnPdfGroupName,
       "cGgsnPdfDomainName": cGgsnPdfDomainName,
       "cGgsnPdfIpAddressType": cGgsnPdfIpAddressType,
       "cGgsnPdfIpAddress": cGgsnPdfIpAddress,
       "cGgsnPdfRowStatus": cGgsnPdfRowStatus,
       "cGgsnPdfReconnectTimeOut": cGgsnPdfReconnectTimeOut,
       "cGgsnPdfReconnectRetries": cGgsnPdfReconnectRetries,
       "cGgsnPdfReconExpPdpDelete": cGgsnPdfReconExpPdpDelete,
       "cGgsnPdfReqRetryTimeOut": cGgsnPdfReqRetryTimeOut,
       "cGgsnPdfReqRetries": cGgsnPdfReqRetries,
       "cGgsnPcscfTable": cGgsnPcscfTable,
       "cGgsnPcscfEntry": cGgsnPcscfEntry,
       "cGgsnPcscfGroupName": cGgsnPcscfGroupName,
       "cGgsnPcscfIpAddressType": cGgsnPcscfIpAddressType,
       "cGgsnPcscfIpAddress": cGgsnPcscfIpAddress,
       "cGgsnPcscfRowStatus": cGgsnPcscfRowStatus,
       "cGgsnMemoryThreshold": cGgsnMemoryThreshold,
       "cGgsnServiceMode": cGgsnServiceMode,
       "cGgsnPlmnTable": cGgsnPlmnTable,
       "cGgsnPlmnEntry": cGgsnPlmnEntry,
       "cGgsnPlmnMcc": cGgsnPlmnMcc,
       "cGgsnPlmnMnc": cGgsnPlmnMnc,
       "cGgsnPlmnRowStatus": cGgsnPlmnRowStatus,
       "cGgsnPlmnScope": cGgsnPlmnScope,
       "cGgsnSessionTimeout": cGgsnSessionTimeout,
       "cGgsnThruputIntervalOne": cGgsnThruputIntervalOne,
       "cGgsnThruputIntervalTwo": cGgsnThruputIntervalTwo,
       "cGgsnCompliance3GppGgsn": cGgsnCompliance3GppGgsn,
       "cGgsnCreateReqV1UpdExistPdp": cGgsnCreateReqV1UpdExistPdp,
       "cGgsnRadAttrSessTimeout": cGgsnRadAttrSessTimeout,
       "cGgsnDownlinkVerifyMsDisable": cGgsnDownlinkVerifyMsDisable,
       "cGgsnSlbMode": cGgsnSlbMode,
       "cGgsnSlbNotif": cGgsnSlbNotif,
       "cGgsnSlbVserverTable": cGgsnSlbVserverTable,
       "cGgsnSlbVserverEntry": cGgsnSlbVserverEntry,
       "cGgsnSlbVserAddrType": cGgsnSlbVserAddrType,
       "cGgsnSlbVserAddress": cGgsnSlbVserAddress,
       "cGgsnSlbVserNextHopAddrType": cGgsnSlbVserNextHopAddrType,
       "cGgsnSlbVserNextHopAddress": cGgsnSlbVserNextHopAddress,
       "cGgsnSlbVserVrfName": cGgsnSlbVserVrfName,
       "cGgsnSlbVserRowStatus": cGgsnSlbVserRowStatus,
       "cGgsnSlbNotifyCacFailure": cGgsnSlbNotifyCacFailure,
       "cGgsnSlbNotifySessionDeletion": cGgsnSlbNotifySessionDeletion,
       "cGgsnStatus": cGgsnStatus,
       "cGgsnVersion": cGgsnVersion,
       "cGgsnActiveNetworkInitPdps": cGgsnActiveNetworkInitPdps,
       "cGgsnActivePppPdps": cGgsnActivePppPdps,
       "cGgsnActivePppRegenPdps": cGgsnActivePppRegenPdps,
       "cGgsnPendingPppRegenPdps": cGgsnPendingPppRegenPdps,
       "cGgsnActiveGtpVersion0Pdps": cGgsnActiveGtpVersion0Pdps,
       "cGgsnActiveGtpVersion1Pdps": cGgsnActiveGtpVersion1Pdps,
       "cGgsnGtpEncapInterface": cGgsnGtpEncapInterface,
       "cGgsnServiceModeStatus": cGgsnServiceModeStatus,
       "cGgsnConfigVersion": cGgsnConfigVersion,
       "cGgsnPrepaidPDPs": cGgsnPrepaidPDPs,
       "cGgsnPostpaidPDPs": cGgsnPostpaidPDPs,
       "cGgsnActivatedIpv6Gtpv0Pdp": cGgsnActivatedIpv6Gtpv0Pdp,
       "cGgsnActivatedIpv6Gtpv1Pdp": cGgsnActivatedIpv6Gtpv1Pdp,
       "cGgsnActivatedIpv6Ms": cGgsnActivatedIpv6Ms,
       "cGgsnGtpEncapsuTable": cGgsnGtpEncapsuTable,
       "cGgsnGtpEncapsuEntry": cGgsnGtpEncapsuEntry,
       "cGgsnGtpEncapsuInterface": cGgsnGtpEncapsuInterface,
       "cGgsnNotifInfo": cGgsnNotifInfo,
       "cGgsnPdfServerAddrType": cGgsnPdfServerAddrType,
       "cGgsnPdfServerAddr": cGgsnPdfServerAddr,
       "cGgsnNotifAccessPointName": cGgsnNotifAccessPointName,
       "cGgsnNotifPdpImsi": cGgsnNotifPdpImsi,
       "cGgsnGlobalErrorTypes": cGgsnGlobalErrorTypes,
       "cGgsnAccessPointErrorTypes": cGgsnAccessPointErrorTypes,
       "cGgsnPacketDataProtoErrorTypes": cGgsnPacketDataProtoErrorTypes,
       "cGgsnNotifPdpMsisdn": cGgsnNotifPdpMsisdn,
       "cGgsnNotifPrefix": cGgsnNotifPrefix,
       "cGgsnNotifications": cGgsnNotifications,
       "cGgsnNotification": cGgsnNotification,
       "cGgsnInServiceNotif": cGgsnInServiceNotif,
       "cGgsnMaintenanceNotif": cGgsnMaintenanceNotif,
       "cGgsnMemThresholdReachedNotif": cGgsnMemThresholdReachedNotif,
       "cGgsnMemThresholdClearedNotif": cGgsnMemThresholdClearedNotif,
       "cGgsnPdfStateUpNotif": cGgsnPdfStateUpNotif,
       "cGgsnPdfStateDownNotif": cGgsnPdfStateDownNotif,
       "cGgsnGlobalErrorNotif": cGgsnGlobalErrorNotif,
       "cGgsnAccessPointNameNotif": cGgsnAccessPointNameNotif,
       "cGgsnPacketDataProtocolNotif": cGgsnPacketDataProtocolNotif,
       "cGgsnMIBConformances": cGgsnMIBConformances,
       "cGgsnMIBCompliances": cGgsnMIBCompliances,
       "cGgsnMIBCompliance": cGgsnMIBCompliance,
       "cGgsnMIBComplianceRev1": cGgsnMIBComplianceRev1,
       "cGgsnMIBComplianceRev2": cGgsnMIBComplianceRev2,
       "cGgsnMIBComplianceRev3": cGgsnMIBComplianceRev3,
       "cGgsnMIBComplianceRev4": cGgsnMIBComplianceRev4,
       "cGgsnMIBComplianceRev5": cGgsnMIBComplianceRev5,
       "cGgsnMIBComplianceRev6": cGgsnMIBComplianceRev6,
       "cGgsnMIBComplianceRev7": cGgsnMIBComplianceRev7,
       "cGgsnMIBComplianceRev8": cGgsnMIBComplianceRev8,
       "cGgsnMIBComplianceRev9": cGgsnMIBComplianceRev9,
       "cGgsnMIBComplianceRev10": cGgsnMIBComplianceRev10,
       "cGgsnMIBGroups": cGgsnMIBGroups,
       "cGgsnStatisticsGroup": cGgsnStatisticsGroup,
       "cGgsnNotifMgmtGroup": cGgsnNotifMgmtGroup,
       "cGgsnConfigurationsGroup": cGgsnConfigurationsGroup,
       "cGgsnNotifGroup": cGgsnNotifGroup,
       "cGgsnStatusGroup": cGgsnStatusGroup,
       "cGgsnConfigurationsGroupRev1": cGgsnConfigurationsGroupRev1,
       "cGgsnUmtsGroup": cGgsnUmtsGroup,
       "cGgsnStatisticsGroupRev1": cGgsnStatisticsGroupRev1,
       "cGgsnNotifGroupRev1": cGgsnNotifGroupRev1,
       "cGgsnConfigurationsGroupRev2": cGgsnConfigurationsGroupRev2,
       "cGgsnStatusGroupRev1": cGgsnStatusGroupRev1,
       "cGgsnNotifInfoGroup": cGgsnNotifInfoGroup,
       "cGgsnNotifGroupRev2": cGgsnNotifGroupRev2,
       "cGgsnNotifInfoGroupRev1": cGgsnNotifInfoGroupRev1,
       "cGgsnNotifMgmtGroupRev1": cGgsnNotifMgmtGroupRev1,
       "cGgsnStatusGroupConfigVer": cGgsnStatusGroupConfigVer,
       "cGgsnConfigurationsGroupR60": cGgsnConfigurationsGroupR60,
       "cGgsnStatisticsGroupR60": cGgsnStatisticsGroupR60,
       "cGgsnStatusGroupR60": cGgsnStatusGroupR60,
       "cGgsnNotifInfoGroupR60": cGgsnNotifInfoGroupR60,
       "cGgsnConfigurationsGroupR60Rev1": cGgsnConfigurationsGroupR60Rev1,
       "cGgsnStatisticsGroupRev2": cGgsnStatisticsGroupRev2,
       "cGgsnStatusGroupR70": cGgsnStatusGroupR70,
       "cGgsnConfigurationsGroupRev3": cGgsnConfigurationsGroupRev3,
       "cGgsnNotifMgmtGroupRev2": cGgsnNotifMgmtGroupRev2,
       "cGgsnNotifGroupRev3": cGgsnNotifGroupRev3,
       "cGgsnNotifInfoGroupRev2": cGgsnNotifInfoGroupRev2,
       "cGgsnConfigurationsGroupRev4": cGgsnConfigurationsGroupRev4,
       "cGgsnStatusGroupR90": cGgsnStatusGroupR90,
       "cGgsnConfigurationsGroupSup1": cGgsnConfigurationsGroupSup1}
)
