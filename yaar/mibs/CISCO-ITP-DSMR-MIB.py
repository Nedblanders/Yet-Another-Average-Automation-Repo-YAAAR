# SNMP MIB module (CISCO-ITP-DSMR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-DSMR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:39:21 2026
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

(CgsccpGttGlobalTitleInd,
 CgsccpGttTransType) = mibBuilder.importSymbols(
    "CISCO-ITP-GSCCP-MIB",
    "CgsccpGttGlobalTitleInd",
    "CgsccpGttTransType")

(cgspCLLICode,
 cgspEventSequenceNumber,
 cgspInstNetwork) = mibBuilder.importSymbols(
    "CISCO-ITP-GSP-MIB",
    "cgspCLLICode",
    "cgspEventSequenceNumber",
    "cgspInstNetwork")

(CmlrAddressDigits,
 CmlrAddressType,
 CmlrId,
 CmlrName,
 CmlrRuleProtocol,
 CmlrRuleSetName) = mibBuilder.importSymbols(
    "CISCO-ITP-MLR-MIB",
    "CmlrAddressDigits",
    "CmlrAddressType",
    "CmlrId",
    "CmlrName",
    "CmlrRuleProtocol",
    "CmlrRuleSetName")

(CItpTcGtaLongDisplay,
 CItpTcNAI,
 CItpTcNetworkName,
 CItpTcNumberingPlan,
 CItpTcPointCode,
 CItpTcSubSystemNumber,
 CItpTcTableLoadStatus,
 CItpTcURL) = mibBuilder.importSymbols(
    "CISCO-ITP-TC-MIB",
    "CItpTcGtaLongDisplay",
    "CItpTcNAI",
    "CItpTcNetworkName",
    "CItpTcNumberingPlan",
    "CItpTcPointCode",
    "CItpTcSubSystemNumber",
    "CItpTcTableLoadStatus",
    "CItpTcURL")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoItpDsmrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300)
)
if mibBuilder.loadTexts:
    ciscoItpDsmrMIB.setRevisions(
        ("2005-05-17 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoItpDsmrMIB.setLastUpdated("200505170000Z")
if mibBuilder.loadTexts:
    ciscoItpDsmrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoItpDsmrMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoItpDsmrMIB.setDescription("The MIB for providing information about Distributed Short Message Routing for Short Message Service Center. This MIB will provide information used to control and measure SS7 messages signalling units in a SS7 Network. Message Signalling Units are routed based on information found in the SCCP, TCAP, MAP, and MAP-user layers. It uses information from these layers to make customizable routing decision based on the following criteria. - message A-address (origination SME) - message B-address (destination SME) - protocol identifier - operation code - called party address - calling party address The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides function similar to SS7 signalling point. The Distributed Short Message Routing will be developed in compliance to the following standards. - GSM MAP v1, v2 and v3 MO SMS formats - GSM MAP SMS user information for MO messages - IS-41 MAP Mobile Originated SMS formats for Revisions A thru D. Acronyms and Terms A-address The originating SME of the short message. AO Application Originated (synonymous with FO). This term is used to refer to an SMS message that is being sent from an application to the SMSC, typically over SMPP. Traffic alerts, stock quotes, sports updates are typically AO. ANSI-41 ANSI standard for defining cellular radio telecommunications inter-system operation. AT Application Terminated (synonymous with FT). This term is used to refer to an SMS message that is being sent to an application from the SMSC, typically over SMPP. Voting traffic is typically AT. B-address The destination SME of the short message. BCH Binary Coded Hexadecimal CdPA The SCCP Called Party Address field. CgPA The SCCP Calling Party Address field. ESME External Short Message Entity. DSMR Distributed Short Message Routing FO Fixed Originated (synonymous with AO) FT Fixed Terminated (synonymous with AT) GSM ITU standard for defining the Global System for Mobile communications. GTT Global Title Translation. A function normally performed in an STP, GTT is the procedure by which the destination signalling point and subsystem number(SSN) is determined from GTA digits (i.e., the global title) present in the signalling message. IMEI International Mobile Equipment Identity IMSI International Mobile Station Identity or International Mobile Subscriber Identity A mobile station identifier typically used in GSM networks, but is also defined for use in IS-41 networks via IS-751. IS-41 ANSI standard for defining cellular radio telecommunications inter-system operation. Unless otherwise stated, this refers to the IS-41-D specification. MAP SS7 Mobile Application Part. This layer provides mobility procedures to SS7 network applications. MAP is generically used to refer to both GSM-MAP, and the IS-41-D MAP Protocol. MC Message Center. Network element responsible for relaying and store-and-forwarding of short messages in ANSI-41 networks. MDN Mobile Directory Number. A 10-digit North American Numbering Plan number assigned to mobile users in IS-41 networks. It may be different from the MIN. MIN Mobile Identification Number. The 10-digit North American Numbering Plan number assigned to mobile users in IS-41 networks. It may be different from the MDN. MLR Multi-layer Routing MO Mobile Originated. This term is used to refer to an SMS message that is being sent from an MS to the SMSC. MS Mobile Subscriber. MS mobile station MSU Message Signal Unit MT Mobile Terminated. This term is used to refer to an SMS message that is being sent from an SMSC to an MS. MTP Message Transfer Part MTP1 Layers 1 (physical) MTP2 Layer 2 (data) and MTP3 Layer 3 (network) M2PA SS7 MTP2-User Peer-to-Peer Adaptation Layer specified by the IETF SIGTRAN working group, which provides SCTP/IP based links for MTP3. M3UA SS7 MTP3 User Adaptation Layer specified by RFC 3332 for MTP3 users like ISUP. RR Round Robin. A balancing algorithm that evenly distributes traffic among available servers. SCCP Signalling Connection Control Part. As part of the SS7 signalling protocol, it provides connectionless and connection-oriented network services above MTP Level 3. SCP Service Control Point. An element of an SS7-based Intelligent Network which performs various service functions, such as number translation, call setup and tear down, etc. SCTP Stream Control Transmission Protocol. A protocol designed by the SigTran working group of the IETF to transport messages reliably over IP networks(RFC 2960). It has been specifically designed with PSTN signalling in mind, but is meant to be a general IP transport protocol. SG Signalling Gateway. SIM Subscriber Identity Module SME Short Message Entity. An entity that may send or receive short messages, and may be fixed or mobile. SM Short Message SMPP Short Message Peer-to-Peer (protocol) SMD-PP Short Message Delivery Point to Point. SMS Short Message Service, as defined in GSM and IS-41-D. SMS-MO Short Message Service Mobile Originated. SMS-MT Short Message Service Mobile Terminated. SMSC Short Message Service Center. Network element responsible for relaying and store-and-forwarding of short messages. SRI Send Routing Information or Send Routing Information for Short Messages. Refers to the procedure by which an SMSC requests the HLR to send current routing information for a particular mobile user. SRI-SM Send Routing Information Short Message SSP Service Switching Point. An element of an SS7-based Intelligent Network that performs call origination, termination, or tandem switching. STP Signal Transfer Point. An element of an SS7-based Intelligent Network that performs routing of the SS7 signalling. SUA SS7 SCCP User Adaptation Layer specified by IETF SIGTRAN for SCCP users, like GSM MAP, UMTS RANAP, CDMA IS-41, CDMA IS-634, IN INAP, CAMEL CAP. TCAP Transaction Capability Application Part. The application layer of the SS7 signalling protocol. UCP Universal Computer Protocol. WRR Weighted Round Robin. A variation of the round robin algorithm that uses server weights to allow uneven distribution of traffic among a set of available servers. All objects defined as Counter32 apply from the time the statement is activated until it is deleted. ********************************************")


# Types definitions


# TEXTUAL-CONVENTIONS



class CdsmrMaximumDigits(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 20),
    )

    if mibBuilder.loadTexts:
        description = "Maximum number of digits that global title address can contain and match rule. The maximum number of digits must be greater than or equal to the length of the specified address. Also, the maximum number of digits must be greater than or equal to minimum number of digits. A value of zero indicates the ranges is not be applied."


class CdsmrMinimumDigits(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 20),
    )

    if mibBuilder.loadTexts:
        description = "Minimum number of digits that global title address can contain and match rule. The minimum number of digits must be greater than or equal to the length of the specified address. A value of zero indicates the ranges is not be applied. does not apply when the global title address length is set to zero."


class CdsmrResultDestinationType(TextualConvention, Integer32):
    status = "current"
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
        *(("none", 1),
          ("gt", 2),
          ("smpp", 3),
          ("ucp", 4),
          ("pc", 5),
          ("pcSsn", 6))
    )

    if mibBuilder.loadTexts:
        description = "List of possible destination types as follows. 'none' : Result not specified. 'gt' : The global title address formatted as CItpTcGtaLongDisplay 'smpp' : Short Message Peer-to-Peer protocol destination. 'ucp' : Universal Computer Protocol destination. 'pc' : Point-code destination. 'pcSsn' : Point-code and subsystem number destination."


class CdsmrResultOctet(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )

    if mibBuilder.loadTexts:
        description = "An octet string that contains various types of output from a rule. The information in this textual convention is formatted as follows: CdsmrResultType: None : Octet string with length of zero. pc : Not applicable pcSsn : Not applicable. gt : The global title address formatted as CItpTcGtaLongDisplay group : Result group formatted as CmlrName. smpp : Result group formatted as CmlrName ucp : Result group formatted as CmlrName block : Not applicable. ruleNext : Not applicable. ruleNumber: Not applicable. deliveryMt: Not applicable. origImsi : Not Applicable origImsiNext: Not Applicable When the result octet is not used as a parameter, not applicable, the length will be set to zero. An octet string specified by an administrator that must be in human-readable form. The names must conform to the allowed characters that can be specified via Command Line Interface(CLI). The names cannot contain control character and should not contain leading or trailing white space."


class CdsmrResultParameters(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("network", 0),
          ("octet", 1),
          ("tranType", 2),
          ("gti", 3),
          ("np", 4),
          ("nai", 5),
          ("pc", 6),
          ("ssn", 7),
          ("ruleNumber", 8))
    )
    if mibBuilder.loadTexts:
        description = "In order to specify the results of DSMR statements different values in the packet can be modified. These values are determined by a combination of variant and operation type. This object indicates which objects will be used to form a result action as follows. This textual convention defines the result actions of DSMR which are determined by a combination of variant and operation type. The possible result actions of DSMR are as follows: 'network' : specifies network 'octet' : specifies octet string 'tranType' : specifies translation type 'gti' : specifies global title indicator 'np' : specifies numbering plan 'nai' : specifies nature of address 'pc' : specifies point-code 'ssn' : specifies subsystem number 'ruleNumber': specifies next rule to execute"


class CdsmrResultType(TextualConvention, Integer32):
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
              12)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("pc", 1),
          ("pcSsn", 2),
          ("gt", 3),
          ("group", 4),
          ("smpp", 5),
          ("ucp", 6),
          ("block", 7),
          ("ruleNext", 8),
          ("ruleNumber", 9),
          ("deliverMt", 10),
          ("origImsi", 11),
          ("origImsiNext", 12))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the result type of DSMR. The possible result types are as follows: 'none' : Result not specified. 'block' : Message will be discarded. 'pc' : Message will be routed using the specified destination point code. 'pcSsn' : Message will be routed using the specified destination point code and subsystem number. destination M3UA or SUA Application Server(AS). 'gt' : Message will be routed using SCCP global title. 'group' : Message will be routed using information specified in result group. 'smpp' : Delivery via Short Message Peer-to-Peer 'ucp' : Delivery via Universal Computer Protocol 'ruleNext' : When address matches entry in table processing will continue with next rule. 'ruleNumber' : When address matches entry in table processing will continue with specified rule. 'deliverMt': Indicates that a delivery attempt should be attempted to the destination SME as a mobile device. 'origImsi': Attempt to obtain the original IMSI address and us it to delivery packet. When the IMSI address is unavailable fail packet. 'origImsiNext': Attempt to obtain the original IMSI address and us it to delivery packet. When the IMSI address is unavailable continue processing with next rule. "


# MIB Managed Objects in the order of their OIDs

_CiscoItpDsmrMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoItpDsmrMIBNotifs = _CiscoItpDsmrMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 0)
)
_CiscoItpDsmrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoItpDsmrMIBObjects = _CiscoItpDsmrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1)
)
_CdsmrScalars_ObjectIdentity = ObjectIdentity
cdsmrScalars = _CdsmrScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 1)
)


class _CdsmrTableLoadNotifEnabled_Type(TruthValue):
    """Custom type cdsmrTableLoadNotifEnabled based on TruthValue"""
    defaultValue = 2


_CdsmrTableLoadNotifEnabled_Type.__name__ = "TruthValue"
_CdsmrTableLoadNotifEnabled_Object = MibScalar
cdsmrTableLoadNotifEnabled = _CdsmrTableLoadNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 1, 1),
    _CdsmrTableLoadNotifEnabled_Type()
)
cdsmrTableLoadNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdsmrTableLoadNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrTableLoadNotifEnabled.setDescription("This object controls the generation of ciscoDsmrTableLoad as follows: 'true(1)' - the generation of ciscoDsmrTableLoad notifications is enabled. 'false(2)' - the generation of ciscoDsmrTableLoad notifications is disabled.")
_CdsmrInstTable_Object = MibTable
cdsmrInstTable = _CdsmrInstTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2)
)
if mibBuilder.loadTexts:
    cdsmrInstTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstTable.setDescription("A table that is used to provide information and measurements related to Distributed Short Message Routing per signalling point. Entries are added to this table via cdsmrInstRowStatus in accordance with the RowStatus convention.")
_CdsmrInstTableEntry_Object = MibTableRow
cdsmrInstTableEntry = _CdsmrInstTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1)
)
cdsmrInstTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
)
if mibBuilder.loadTexts:
    cdsmrInstTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstTableEntry.setDescription("Each entry in this table provides information on each signalling point supported by this device.")
_CdsmrInstLastChanged_Type = TimeStamp
_CdsmrInstLastChanged_Object = MibTableColumn
cdsmrInstLastChanged = _CdsmrInstLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 1),
    _CdsmrInstLastChanged_Type()
)
cdsmrInstLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstLastChanged.setDescription("The value of sysUpTime at the time of the last creation or deletion of an entry in the Multi-Layer configurations defined for this signalling point. If the local network management subsystem is re-initialized, then this object contains the sysUpTime at the time when this occurred. This value can be used to prevent unnecessary walks of the various tables supporting Distributed Short Message Routing.")
_CdsmrInstLastLoadTime_Type = TimeStamp
_CdsmrInstLastLoadTime_Object = MibTableColumn
cdsmrInstLastLoadTime = _CdsmrInstLastLoadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 2),
    _CdsmrInstLastLoadTime_Type()
)
cdsmrInstLastLoadTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstLastLoadTime.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstLastLoadTime.setDescription("The value of sysUpTime at the time of the last load of a file supporting Distributed Short Message Routing for this signalling point.")
_CdsmrInstLoadStatus_Type = CItpTcTableLoadStatus
_CdsmrInstLoadStatus_Object = MibTableColumn
cdsmrInstLoadStatus = _CdsmrInstLoadStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 3),
    _CdsmrInstLoadStatus_Type()
)
cdsmrInstLoadStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstLoadStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstLoadStatus.setDescription("The status of the current load or status from the prior load operation. This object will have a value of loadInProgress while the load operation is in progress. The cdsmrInstLastLoadTime contains a timestamp indicating when the load operation is completed.")
_CdsmrInstLastURL_Type = CItpTcURL
_CdsmrInstLastURL_Object = MibTableColumn
cdsmrInstLastURL = _CdsmrInstLastURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 4),
    _CdsmrInstLastURL_Type()
)
cdsmrInstLastURL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstLastURL.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstLastURL.setDescription("The last URL used to load a file used to configure Distributed Short Message Routing.")
_CdsmrInstDeliveredSmppCounts_Type = Counter32
_CdsmrInstDeliveredSmppCounts_Object = MibTableColumn
cdsmrInstDeliveredSmppCounts = _CdsmrInstDeliveredSmppCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 5),
    _CdsmrInstDeliveredSmppCounts_Type()
)
cdsmrInstDeliveredSmppCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstDeliveredSmppCounts.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstDeliveredSmppCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstDeliveredSmppCounts.setDescription("Count of the number of times a packet was routed using Short Message Peer-to-Peer protocol.")
_CdsmrInstDeliveredUcpCounts_Type = Counter32
_CdsmrInstDeliveredUcpCounts_Object = MibTableColumn
cdsmrInstDeliveredUcpCounts = _CdsmrInstDeliveredUcpCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 6),
    _CdsmrInstDeliveredUcpCounts_Type()
)
cdsmrInstDeliveredUcpCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstDeliveredUcpCounts.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstDeliveredUcpCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstDeliveredUcpCounts.setDescription("Count of the number of times a packet was routed using Universal Computer Protocol(UCP).")
_CdsmrInstDeliveredGsmCounts_Type = Counter32
_CdsmrInstDeliveredGsmCounts_Object = MibTableColumn
cdsmrInstDeliveredGsmCounts = _CdsmrInstDeliveredGsmCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 7),
    _CdsmrInstDeliveredGsmCounts_Type()
)
cdsmrInstDeliveredGsmCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstDeliveredGsmCounts.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstDeliveredGsmCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstDeliveredGsmCounts.setDescription("Count of the number of times a GSM packet was delivered.")
_CdsmrInstDeferredGsmCounts_Type = Counter32
_CdsmrInstDeferredGsmCounts_Object = MibTableColumn
cdsmrInstDeferredGsmCounts = _CdsmrInstDeferredGsmCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 8),
    _CdsmrInstDeferredGsmCounts_Type()
)
cdsmrInstDeferredGsmCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstDeferredGsmCounts.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstDeferredGsmCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstDeferredGsmCounts.setDescription("Count of the number of times a GSM packet was deferred.")
_CdsmrInstGsmStatusReports_Type = Counter32
_CdsmrInstGsmStatusReports_Object = MibTableColumn
cdsmrInstGsmStatusReports = _CdsmrInstGsmStatusReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 9),
    _CdsmrInstGsmStatusReports_Type()
)
cdsmrInstGsmStatusReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstGsmStatusReports.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstGsmStatusReports.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstGsmStatusReports.setDescription("Count of the number GSM status reports issued by device.")
_CdsmrInstUcpNotifications_Type = Counter32
_CdsmrInstUcpNotifications_Object = MibTableColumn
cdsmrInstUcpNotifications = _CdsmrInstUcpNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 10),
    _CdsmrInstUcpNotifications_Type()
)
cdsmrInstUcpNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstUcpNotifications.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstUcpNotifications.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstUcpNotifications.setDescription("Count of the number UCP notifications issued by device.")
_CdsmrInstSmppDeliveryReceipts_Type = Counter32
_CdsmrInstSmppDeliveryReceipts_Object = MibTableColumn
cdsmrInstSmppDeliveryReceipts = _CdsmrInstSmppDeliveryReceipts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 11),
    _CdsmrInstSmppDeliveryReceipts_Type()
)
cdsmrInstSmppDeliveryReceipts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstSmppDeliveryReceipts.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstSmppDeliveryReceipts.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstSmppDeliveryReceipts.setDescription("Count of the number SMPP delivery receipts issued by device.")
_CdsmrInstRoutingFailures_Type = Counter32
_CdsmrInstRoutingFailures_Object = MibTableColumn
cdsmrInstRoutingFailures = _CdsmrInstRoutingFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 12),
    _CdsmrInstRoutingFailures_Type()
)
cdsmrInstRoutingFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstRoutingFailures.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstRoutingFailures.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstRoutingFailures.setDescription("Count of the number of times a packet could not be delivered because route was not configured.")
_CdsmrInstResultFailures_Type = Counter32
_CdsmrInstResultFailures_Object = MibTableColumn
cdsmrInstResultFailures = _CdsmrInstResultFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 13),
    _CdsmrInstResultFailures_Type()
)
cdsmrInstResultFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstResultFailures.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstResultFailures.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstResultFailures.setDescription("Count of the number of times processing of packet did not produce valid result.")
_CdsmrInstInternalErrors_Type = Counter32
_CdsmrInstInternalErrors_Object = MibTableColumn
cdsmrInstInternalErrors = _CdsmrInstInternalErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 14),
    _CdsmrInstInternalErrors_Type()
)
cdsmrInstInternalErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstInternalErrors.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstInternalErrors.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstInternalErrors.setDescription("Count of the number of times processing of packet was not completed due to internal error.")
_CdsmrInstParseErrors_Type = Counter32
_CdsmrInstParseErrors_Object = MibTableColumn
cdsmrInstParseErrors = _CdsmrInstParseErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 15),
    _CdsmrInstParseErrors_Type()
)
cdsmrInstParseErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstParseErrors.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstParseErrors.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstParseErrors.setDescription("Count of the number of times processing of packet was not completed due to parsing error.")
_CdsmrInstResourceErrors_Type = Counter32
_CdsmrInstResourceErrors_Object = MibTableColumn
cdsmrInstResourceErrors = _CdsmrInstResourceErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 16),
    _CdsmrInstResourceErrors_Type()
)
cdsmrInstResourceErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstResourceErrors.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstResourceErrors.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstResourceErrors.setDescription("Count of the number of times processing of packet was not completed due to unavailable resources on device.")
_CdsmrInstProvisioningErrors_Type = Counter32
_CdsmrInstProvisioningErrors_Object = MibTableColumn
cdsmrInstProvisioningErrors = _CdsmrInstProvisioningErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 17),
    _CdsmrInstProvisioningErrors_Type()
)
cdsmrInstProvisioningErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstProvisioningErrors.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstProvisioningErrors.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstProvisioningErrors.setDescription("Count of the number of times processing of packet was not completed due to provisioning errors on device.")
_CdsmrInstDestUnreachableErrors_Type = Counter32
_CdsmrInstDestUnreachableErrors_Object = MibTableColumn
cdsmrInstDestUnreachableErrors = _CdsmrInstDestUnreachableErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 18),
    _CdsmrInstDestUnreachableErrors_Type()
)
cdsmrInstDestUnreachableErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstDestUnreachableErrors.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstDestUnreachableErrors.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstDestUnreachableErrors.setDescription("Count of the number of times packet was not routed because destination was unreachable.")
_CdsmrInstDestSignalErrors_Type = Counter32
_CdsmrInstDestSignalErrors_Object = MibTableColumn
cdsmrInstDestSignalErrors = _CdsmrInstDestSignalErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 19),
    _CdsmrInstDestSignalErrors_Type()
)
cdsmrInstDestSignalErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstDestSignalErrors.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstDestSignalErrors.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstDestSignalErrors.setDescription("Count of the number of times packet was not routed because destination had signal error.")
_CdsmrInstTimeOuts_Type = Counter32
_CdsmrInstTimeOuts_Object = MibTableColumn
cdsmrInstTimeOuts = _CdsmrInstTimeOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 20),
    _CdsmrInstTimeOuts_Type()
)
cdsmrInstTimeOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstTimeOuts.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstTimeOuts.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstTimeOuts.setDescription("Count of the number of times packet was not delivered due to timeout.")
_CdsmrInstBlockedPackets_Type = Counter32
_CdsmrInstBlockedPackets_Object = MibTableColumn
cdsmrInstBlockedPackets = _CdsmrInstBlockedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 21),
    _CdsmrInstBlockedPackets_Type()
)
cdsmrInstBlockedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstBlockedPackets.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstBlockedPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstBlockedPackets.setDescription("Count of the number of times packets were blocked by processing.")
_CdsmrInstRoutingRequestsRcvdGsm_Type = Counter32
_CdsmrInstRoutingRequestsRcvdGsm_Object = MibTableColumn
cdsmrInstRoutingRequestsRcvdGsm = _CdsmrInstRoutingRequestsRcvdGsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 22),
    _CdsmrInstRoutingRequestsRcvdGsm_Type()
)
cdsmrInstRoutingRequestsRcvdGsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstRoutingRequestsRcvdGsm.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstRoutingRequestsRcvdGsm.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstRoutingRequestsRcvdGsm.setDescription("Count of the number of routing requests received were traffic was GSM based.")
_CdsmrInstRoutingRequestsRcvdIs41_Type = Counter32
_CdsmrInstRoutingRequestsRcvdIs41_Object = MibTableColumn
cdsmrInstRoutingRequestsRcvdIs41 = _CdsmrInstRoutingRequestsRcvdIs41_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 23),
    _CdsmrInstRoutingRequestsRcvdIs41_Type()
)
cdsmrInstRoutingRequestsRcvdIs41.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstRoutingRequestsRcvdIs41.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstRoutingRequestsRcvdIs41.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstRoutingRequestsRcvdIs41.setDescription("Count of the number of routing requests received were traffic was IS-41 based.")
_CdsmrInstRoutingRequestsRcvdUcp_Type = Counter32
_CdsmrInstRoutingRequestsRcvdUcp_Object = MibTableColumn
cdsmrInstRoutingRequestsRcvdUcp = _CdsmrInstRoutingRequestsRcvdUcp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 24),
    _CdsmrInstRoutingRequestsRcvdUcp_Type()
)
cdsmrInstRoutingRequestsRcvdUcp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstRoutingRequestsRcvdUcp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstRoutingRequestsRcvdUcp.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstRoutingRequestsRcvdUcp.setDescription("Count of the number of routing requests received were traffic was UCP based.")
_CdsmrInstRoutingRequestsRcvdSmpp_Type = Counter32
_CdsmrInstRoutingRequestsRcvdSmpp_Object = MibTableColumn
cdsmrInstRoutingRequestsRcvdSmpp = _CdsmrInstRoutingRequestsRcvdSmpp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 25),
    _CdsmrInstRoutingRequestsRcvdSmpp_Type()
)
cdsmrInstRoutingRequestsRcvdSmpp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrInstRoutingRequestsRcvdSmpp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstRoutingRequestsRcvdSmpp.setUnits("packets")
if mibBuilder.loadTexts:
    cdsmrInstRoutingRequestsRcvdSmpp.setDescription("Count of the number of routing requests received were traffic was SMPP based.")
_CdsmrInstRowStatus_Type = RowStatus
_CdsmrInstRowStatus_Object = MibTableColumn
cdsmrInstRowStatus = _CdsmrInstRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 2, 1, 26),
    _CdsmrInstRowStatus_Type()
)
cdsmrInstRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrInstRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrInstRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cdsmrInstTable following the RowStatus textual convention.")
_CdsmrResultGroupTable_Object = MibTable
cdsmrResultGroupTable = _CdsmrResultGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 3)
)
if mibBuilder.loadTexts:
    cdsmrResultGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGroupTable.setDescription("A table used to identify a group of results and define parameter that apply to all result within the group. Entries are added to this table via cdsmrResultGroupRowStatus in accordance with the RowStatus convention.")
_CdsmrResultGroupTableEntry_Object = MibTableRow
cdsmrResultGroupTableEntry = _CdsmrResultGroupTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 3, 1)
)
cdsmrResultGroupTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrResultGroupName"),
)
if mibBuilder.loadTexts:
    cdsmrResultGroupTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGroupTableEntry.setDescription("This table is used to define a collection of results.")
_CdsmrResultGroupName_Type = CmlrName
_CdsmrResultGroupName_Object = MibTableColumn
cdsmrResultGroupName = _CdsmrResultGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 3, 1, 1),
    _CdsmrResultGroupName_Type()
)
cdsmrResultGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsmrResultGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGroupName.setDescription("A name used to define a result group.")


class _CdsmrResultGroupServerType_Type(Integer32):
    """Custom type cdsmrResultGroupServerType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("esme", 1),
          ("smsc", 2))
    )


_CdsmrResultGroupServerType_Type.__name__ = "Integer32"
_CdsmrResultGroupServerType_Object = MibTableColumn
cdsmrResultGroupServerType = _CdsmrResultGroupServerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 3, 1, 2),
    _CdsmrResultGroupServerType_Type()
)
cdsmrResultGroupServerType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultGroupServerType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGroupServerType.setDescription("This object specifies the server type as follows. 'esme' - Indicates this result group represents an external short message entity (ESME). Coding this parameter will allow the user to enter ESME specific parameters and enable the Distributed Short Message Routing to properly characterize the routing of the message. 'smsc' - Indicates this result group represents a short message service center (SMSC). Coding this parameter will allow the user to enter SMSC specific parameters and enable the Distributed Short Message Routing to properly characterize the routing of the message.")


class _CdsmrResultGroupCdrConsolidation_Type(OctetString):
    """Custom type cdsmrResultGroupCdrConsolidation based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 5),
    )


_CdsmrResultGroupCdrConsolidation_Type.__name__ = "OctetString"
_CdsmrResultGroupCdrConsolidation_Object = MibTableColumn
cdsmrResultGroupCdrConsolidation = _CdsmrResultGroupCdrConsolidation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 3, 1, 3),
    _CdsmrResultGroupCdrConsolidation_Type()
)
cdsmrResultGroupCdrConsolidation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultGroupCdrConsolidation.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGroupCdrConsolidation.setDescription("The object provides a one to five ASCII characters ESME (large account) consolidation string. This object only applies when the cdsmrResultGroupServerType object specifies ESME. The object returns the null string when not specified.")


class _CdsmrResultGroupIdentifier_Type(Unsigned32):
    """Custom type cdsmrResultGroupIdentifier based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(100, 9999),
    )


_CdsmrResultGroupIdentifier_Type.__name__ = "Unsigned32"
_CdsmrResultGroupIdentifier_Object = MibTableColumn
cdsmrResultGroupIdentifier = _CdsmrResultGroupIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 3, 1, 4),
    _CdsmrResultGroupIdentifier_Type()
)
cdsmrResultGroupIdentifier.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultGroupIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGroupIdentifier.setDescription("The object provides a ESME (large account) identifier. This object only applies when the cdsmrResultGroupServerType object specifies ESME. The zero value is usedt to indicate that the object has not been specified.")


class _CdsmrResultGroupQueueLimit_Type(Unsigned32):
    """Custom type cdsmrResultGroupQueueLimit based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000),
    )


_CdsmrResultGroupQueueLimit_Type.__name__ = "Unsigned32"
_CdsmrResultGroupQueueLimit_Object = MibTableColumn
cdsmrResultGroupQueueLimit = _CdsmrResultGroupQueueLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 3, 1, 5),
    _CdsmrResultGroupQueueLimit_Type()
)
cdsmrResultGroupQueueLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultGroupQueueLimit.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGroupQueueLimit.setDescription("This object defines the maximum number of elements on outbound queue for any destination. The value of 0 indicates that there is no limit on the number of entries.")
_CdsmrResultGroupQueueTimeLimit_Type = Unsigned32
_CdsmrResultGroupQueueTimeLimit_Object = MibTableColumn
cdsmrResultGroupQueueTimeLimit = _CdsmrResultGroupQueueTimeLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 3, 1, 6),
    _CdsmrResultGroupQueueTimeLimit_Type()
)
cdsmrResultGroupQueueTimeLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultGroupQueueTimeLimit.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGroupQueueTimeLimit.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdsmrResultGroupQueueTimeLimit.setDescription("Maximum time element can exist in outbound queue.")


class _CdsmrResultGroupMatchSmppId_Type(OctetString):
    """Custom type cdsmrResultGroupMatchSmppId based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 15),
    )


_CdsmrResultGroupMatchSmppId_Type.__name__ = "OctetString"
_CdsmrResultGroupMatchSmppId_Object = MibTableColumn
cdsmrResultGroupMatchSmppId = _CdsmrResultGroupMatchSmppId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 3, 1, 7),
    _CdsmrResultGroupMatchSmppId_Type()
)
cdsmrResultGroupMatchSmppId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultGroupMatchSmppId.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGroupMatchSmppId.setDescription("When specified this object provides 1 to 15 character ESME system identifier. This object only applies when the cdsmrResultGroupServerType object specifies ESME.")


class _CdsmrResultGroupMatchSmppType_Type(OctetString):
    """Custom type cdsmrResultGroupMatchSmppType based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 12),
    )


_CdsmrResultGroupMatchSmppType_Type.__name__ = "OctetString"
_CdsmrResultGroupMatchSmppType_Object = MibTableColumn
cdsmrResultGroupMatchSmppType = _CdsmrResultGroupMatchSmppType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 3, 1, 8),
    _CdsmrResultGroupMatchSmppType_Type()
)
cdsmrResultGroupMatchSmppType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultGroupMatchSmppType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGroupMatchSmppType.setDescription("When specified this object provides 1 to 12 character ESME system type. This object only applies when the cdsmrResultGroupServerType object specifies ESME. When this object is not specified it will return the null sting.")


class _CdsmrResultGroupMatchUcpId_Type(OctetString):
    """Custom type cdsmrResultGroupMatchUcpId based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CdsmrResultGroupMatchUcpId_Type.__name__ = "OctetString"
_CdsmrResultGroupMatchUcpId_Object = MibTableColumn
cdsmrResultGroupMatchUcpId = _CdsmrResultGroupMatchUcpId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 3, 1, 9),
    _CdsmrResultGroupMatchUcpId_Type()
)
cdsmrResultGroupMatchUcpId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultGroupMatchUcpId.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGroupMatchUcpId.setDescription("The object provides 1 to 16 character ESME ESME UCP address code. This object only applies when the cdsmrResultGroupServerType object specifies ESME.")
_CdsmrResultGroupRowStatus_Type = RowStatus
_CdsmrResultGroupRowStatus_Object = MibTableColumn
cdsmrResultGroupRowStatus = _CdsmrResultGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 3, 1, 10),
    _CdsmrResultGroupRowStatus_Type()
)
cdsmrResultGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGroupRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cdsmrResultGroupTable following the RowStatus textual convention.")
_CdsmrResultIpTable_Object = MibTable
cdsmrResultIpTable = _CdsmrResultIpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 4)
)
if mibBuilder.loadTexts:
    cdsmrResultIpTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultIpTable.setDescription("A table used to configure parameters to allow destination to be establish at request of partner. Entries are added to this table via cdsmrResultIpRowStatus in accordance with the RowStatus convention.")
_CdsmrResultIpTableEntry_Object = MibTableRow
cdsmrResultIpTableEntry = _CdsmrResultIpTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 4, 1)
)
cdsmrResultIpTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrResultGroupName"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrResultIpNumber"),
)
if mibBuilder.loadTexts:
    cdsmrResultIpTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultIpTableEntry.setDescription("This table is used to define a list of IP addresses and ports from which destination and establish connection.")
_CdsmrResultIpNumber_Type = CmlrId
_CdsmrResultIpNumber_Object = MibTableColumn
cdsmrResultIpNumber = _CdsmrResultIpNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 4, 1, 1),
    _CdsmrResultIpNumber_Type()
)
cdsmrResultIpNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsmrResultIpNumber.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultIpNumber.setDescription("This object specifies the index for a list of results specified per result group. ")
_CdsmrResultIpRemotePortNumber_Type = InetPortNumber
_CdsmrResultIpRemotePortNumber_Object = MibTableColumn
cdsmrResultIpRemotePortNumber = _CdsmrResultIpRemotePortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 4, 1, 2),
    _CdsmrResultIpRemotePortNumber_Type()
)
cdsmrResultIpRemotePortNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultIpRemotePortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultIpRemotePortNumber.setDescription("Remote port number used to establish connection. The value of zero indicates that any port number will be accepted.")
_CdsmrResultIpRemoteIpAddrType_Type = InetAddressType
_CdsmrResultIpRemoteIpAddrType_Object = MibTableColumn
cdsmrResultIpRemoteIpAddrType = _CdsmrResultIpRemoteIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 4, 1, 3),
    _CdsmrResultIpRemoteIpAddrType_Type()
)
cdsmrResultIpRemoteIpAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultIpRemoteIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultIpRemoteIpAddrType.setDescription("This object contains the type of the remote IP address used to create an session.")
_CdsmrResultIpRemoteIpAddress_Type = InetAddress
_CdsmrResultIpRemoteIpAddress_Object = MibTableColumn
cdsmrResultIpRemoteIpAddress = _CdsmrResultIpRemoteIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 4, 1, 4),
    _CdsmrResultIpRemoteIpAddress_Type()
)
cdsmrResultIpRemoteIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultIpRemoteIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultIpRemoteIpAddress.setDescription("This object contains the remote IP address allowed to request the session.")
_CdsmrResultIpProfileName_Type = CmlrName
_CdsmrResultIpProfileName_Object = MibTableColumn
cdsmrResultIpProfileName = _CdsmrResultIpProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 4, 1, 5),
    _CdsmrResultIpProfileName_Type()
)
cdsmrResultIpProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultIpProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultIpProfileName.setDescription("The name of the profile used to specify parameter for session as follows. 'smpp': cdsmrSmppProfileName 'ucp': cdsmrUcpProfileName For all other values this object is ignored.")


class _CdsmrResultIpWeight_Type(Integer32):
    """Custom type cdsmrResultIpWeight based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CdsmrResultIpWeight_Type.__name__ = "Integer32"
_CdsmrResultIpWeight_Object = MibTableColumn
cdsmrResultIpWeight = _CdsmrResultIpWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 4, 1, 6),
    _CdsmrResultIpWeight_Type()
)
cdsmrResultIpWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultIpWeight.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultIpWeight.setDescription("This object specifies the weight applied to the weighted round robin distribution algorithm used for multi-layer result group. An integer value in the range of 0 to 10. A value of ten indicates the resource should be selected ten times more than a resource assigned a weight of one.")
_CdsmrResultIpRowStatus_Type = RowStatus
_CdsmrResultIpRowStatus_Object = MibTableColumn
cdsmrResultIpRowStatus = _CdsmrResultIpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 4, 1, 7),
    _CdsmrResultIpRowStatus_Type()
)
cdsmrResultIpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultIpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultIpRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cdsmrResultIpTable following the RowStatus textual convention.")
_CdsmrResultTable_Object = MibTable
cdsmrResultTable = _CdsmrResultTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5)
)
if mibBuilder.loadTexts:
    cdsmrResultTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultTable.setDescription("A table used to configure parameters for destination resources. The result group lists the appropriate destination resources, and the mechanism used to select a single destination for a given packet. State information is determined for each possible destination. Entries are added to this table via cdsmrResultRowStatus in accordance with the RowStatus convention.")
_CdsmrResultTableEntry_Object = MibTableRow
cdsmrResultTableEntry = _CdsmrResultTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1)
)
cdsmrResultTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrResultGroupName"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrResultNumber"),
)
if mibBuilder.loadTexts:
    cdsmrResultTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultTableEntry.setDescription("This table is used to define a collection of multi-layer routing statements.")
_CdsmrResultNumber_Type = CmlrId
_CdsmrResultNumber_Object = MibTableColumn
cdsmrResultNumber = _CdsmrResultNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 1),
    _CdsmrResultNumber_Type()
)
cdsmrResultNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsmrResultNumber.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultNumber.setDescription("This object specifies the index for a list of results specified per result group. ")
_CdsmrResultDestinationType_Type = CdsmrResultDestinationType
_CdsmrResultDestinationType_Object = MibTableColumn
cdsmrResultDestinationType = _CdsmrResultDestinationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 2),
    _CdsmrResultDestinationType_Type()
)
cdsmrResultDestinationType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultDestinationType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultDestinationType.setDescription("Destination type.")
_CdsmrResultParameters_Type = CdsmrResultParameters
_CdsmrResultParameters_Object = MibTableColumn
cdsmrResultParameters = _CdsmrResultParameters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 3),
    _CdsmrResultParameters_Type()
)
cdsmrResultParameters.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultParameters.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultParameters.setDescription("Many of the result parameter used creating result are optional. This object is used to indicate which options are provided as follows. 'tranType' : cdsmrResultTransType 'gti' : cdsmrResultGti 'np' : cdsmrResultNp 'nai' : cdsmrResultNai 'pc' : cdsmrResultPc 'ssn' : cdsmrResultSsn ")
_CdsmrResultDestinationName_Type = CmlrName
_CdsmrResultDestinationName_Object = MibTableColumn
cdsmrResultDestinationName = _CdsmrResultDestinationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 4),
    _CdsmrResultDestinationName_Type()
)
cdsmrResultDestinationName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultDestinationName.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultDestinationName.setDescription("The name of the destination as follows based on cdsmrResultDestinationType: 'smpp': cdsmrSmppDestName 'ucp': cdsmrUcpDestName For all other values this object is ignored.")
_CdsmrResultPc_Type = CItpTcPointCode
_CdsmrResultPc_Object = MibTableColumn
cdsmrResultPc = _CdsmrResultPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 5),
    _CdsmrResultPc_Type()
)
cdsmrResultPc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultPc.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultPc.setDescription("A destination point code that must exist in the MTP3 routing table, and its state is extracted from MTP3 for availability purposes. This object only has applies when the cdsmrResultDestinationType object has the 'pc' or 'pcSsn' values. Otherwise, this object will return zero value.")
_CdsmrResultSsn_Type = CItpTcSubSystemNumber
_CdsmrResultSsn_Object = MibTableColumn
cdsmrResultSsn = _CdsmrResultSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 6),
    _CdsmrResultSsn_Type()
)
cdsmrResultSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultSsn.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultSsn.setDescription("The subsystem number to be inserted into MSU. This object only has applies when the cdsmrResultDestinationType object has the 'pcSsn' value. Otherwise, this object will return zero value.")
_CdsmrResultGt_Type = CItpTcGtaLongDisplay
_CdsmrResultGt_Object = MibTableColumn
cdsmrResultGt = _CdsmrResultGt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 7),
    _CdsmrResultGt_Type()
)
cdsmrResultGt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultGt.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGt.setDescription("The global title address. When the length of the global title address is zero it specified a wildcard match and all global title will match GTA clause of rule. This object only applies when the CdsmrResultDestinationType is set to 'gt' value.")
_CdsmrResultTransType_Type = CgsccpGttTransType
_CdsmrResultTransType_Object = MibTableColumn
cdsmrResultTransType = _CdsmrResultTransType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 8),
    _CdsmrResultTransType_Type()
)
cdsmrResultTransType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultTransType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultTransType.setDescription("The translation type specified within the address in the message signal unit. This object only applies when the CdsmrResultDestinationType is set to 'gt' value and the 'tranType' bit is set in the cdsmrResultResultParameters object.")
_CdsmrResultGti_Type = CgsccpGttGlobalTitleInd
_CdsmrResultGti_Object = MibTableColumn
cdsmrResultGti = _CdsmrResultGti_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 9),
    _CdsmrResultGti_Type()
)
cdsmrResultGti.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultGti.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultGti.setDescription("The global title indicator value for the global tile address specified within the message signal unit. This object only applies when the CdsmrResultDestinationType is set to 'gt' value.")
_CdsmrResultNp_Type = CItpTcNumberingPlan
_CdsmrResultNp_Object = MibTableColumn
cdsmrResultNp = _CdsmrResultNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 10),
    _CdsmrResultNp_Type()
)
cdsmrResultNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultNp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultNp.setDescription("The numbering plan for the global tile address specified within the message signal unit. This object only applies when the CdsmrResultDestinationType is set to 'gt' value.")
_CdsmrResultNai_Type = CItpTcNAI
_CdsmrResultNai_Object = MibTableColumn
cdsmrResultNai = _CdsmrResultNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 11),
    _CdsmrResultNai_Type()
)
cdsmrResultNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultNai.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultNai.setDescription("The nature of specified address for the global tile address specified within the message signal unit. This object only applies when the cdsmrResultDestinationType is set to 'gt' value.")


class _CdsmrResultWeight_Type(Integer32):
    """Custom type cdsmrResultWeight based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CdsmrResultWeight_Type.__name__ = "Integer32"
_CdsmrResultWeight_Object = MibTableColumn
cdsmrResultWeight = _CdsmrResultWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 12),
    _CdsmrResultWeight_Type()
)
cdsmrResultWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultWeight.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultWeight.setDescription("This object specifies the weight applied to the weighted round robin distribution algorithm used for multi-layer result group. An integer value in the range of 0 to 10. A value of ten indicates the resource should be selected ten times more than a resource assigned a weight of one.")
_CdsmrResultNetwork_Type = CItpTcNetworkName
_CdsmrResultNetwork_Object = MibTableColumn
cdsmrResultNetwork = _CdsmrResultNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 13),
    _CdsmrResultNetwork_Type()
)
cdsmrResultNetwork.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultNetwork.setDescription("The network name is used to indicate the network in which the result operation will be performed.")
_CdsmrResultCounts_Type = Counter32
_CdsmrResultCounts_Object = MibTableColumn
cdsmrResultCounts = _CdsmrResultCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 14),
    _CdsmrResultCounts_Type()
)
cdsmrResultCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrResultCounts.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultCounts.setUnits("matches")
if mibBuilder.loadTexts:
    cdsmrResultCounts.setDescription("Number of times this entry was invoked.")
_CdsmrResultRowStatus_Type = RowStatus
_CdsmrResultRowStatus_Object = MibTableColumn
cdsmrResultRowStatus = _CdsmrResultRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 5, 1, 15),
    _CdsmrResultRowStatus_Type()
)
cdsmrResultRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrResultRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrResultRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cdsmrResultTable following the RowStatus textual convention.")
_CdsmrAddressTable_Object = MibTable
cdsmrAddressTable = _CdsmrAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6)
)
if mibBuilder.loadTexts:
    cdsmrAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressTable.setDescription("A table used to create a collection of addresses that can be searched for exact or best matches. Entries are added to this table via cdsmrAddressRowStatus in accordance with the RowStatus convention.")
_CdsmrAddressTableEntry_Object = MibTableRow
cdsmrAddressTableEntry = _CdsmrAddressTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1)
)
cdsmrAddressTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrAddressTableName"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrAddressType"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrAddressDigits"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrAddressExactMatch"),
)
if mibBuilder.loadTexts:
    cdsmrAddressTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressTableEntry.setDescription("Each entry in the cdsmrAddressTable is used to search for matches within a messages signalling unit. Message signalling that match a particular rule can be directed to cdsmrAddressTable to allow MSU to be directed or modified based on address information. The table is searched using information specified in the rule in cdsmrRuleTable Table.")
_CdsmrAddressTableName_Type = CmlrName
_CdsmrAddressTableName_Object = MibTableColumn
cdsmrAddressTableName = _CdsmrAddressTableName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 1),
    _CdsmrAddressTableName_Type()
)
cdsmrAddressTableName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsmrAddressTableName.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressTableName.setDescription("A name used to define a collection of addresses used to route and modify messages signalling units.")
_CdsmrAddressType_Type = CmlrAddressType
_CdsmrAddressType_Object = MibTableColumn
cdsmrAddressType = _CdsmrAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 2),
    _CdsmrAddressType_Type()
)
cdsmrAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsmrAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressType.setDescription("The type of addresses in the address tables. The different types will be used to determine how to format and convert cdsmrAddressDigits.")
_CdsmrAddressDigits_Type = CmlrAddressDigits
_CdsmrAddressDigits_Object = MibTableColumn
cdsmrAddressDigits = _CdsmrAddressDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 3),
    _CdsmrAddressDigits_Type()
)
cdsmrAddressDigits.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsmrAddressDigits.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressDigits.setDescription("The digits of the address in following formats as indicated by cdsmrAddressType object. 'hexadecimal' - The digits are hexadecimal digits specified in ASCII as follows. '0123456789ABCDEF'")
_CdsmrAddressExactMatch_Type = TruthValue
_CdsmrAddressExactMatch_Object = MibTableColumn
cdsmrAddressExactMatch = _CdsmrAddressExactMatch_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 4),
    _CdsmrAddressExactMatch_Type()
)
cdsmrAddressExactMatch.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsmrAddressExactMatch.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressExactMatch.setDescription("This object indicates that the address specified by cdsmrAddressDigits object must exactly match value in message signalling unit. 'true' - Exact match is specified. 'false' - Best match is specified.")
_CdsmrAddressResultParameters_Type = CdsmrResultParameters
_CdsmrAddressResultParameters_Object = MibTableColumn
cdsmrAddressResultParameters = _CdsmrAddressResultParameters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 5),
    _CdsmrAddressResultParameters_Type()
)
cdsmrAddressResultParameters.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrAddressResultParameters.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressResultParameters.setDescription("Many of the result parameter used in the processing of address table have default values. These values are determined by a combination of variant and operation type. This object will be provide information which parameter used in setting results have been specified as follows. 'network' : cdsmrAddressSetResultNetwork 'octet' : cdsmrAddressSetResultOctet 'tranType' : cdsmrAddressResultTransType 'gti' : cdsmrAddressResultGti 'np' : cdsmrAddressResultNp 'nai' : cdsmrAddressResultNai 'pc' : cdsmrAddressResultPc 'ssn' : cdsmrAddressResultSsn")
_CdsmrAddressResultNetwork_Type = CItpTcNetworkName
_CdsmrAddressResultNetwork_Object = MibTableColumn
cdsmrAddressResultNetwork = _CdsmrAddressResultNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 6),
    _CdsmrAddressResultNetwork_Type()
)
cdsmrAddressResultNetwork.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrAddressResultNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressResultNetwork.setDescription("The network name is used to indicate the network in which the result operation will be performed.")
_CdsmrAddressResultType_Type = CdsmrResultType
_CdsmrAddressResultType_Object = MibTableColumn
cdsmrAddressResultType = _CdsmrAddressResultType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 7),
    _CdsmrAddressResultType_Type()
)
cdsmrAddressResultType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrAddressResultType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressResultType.setDescription("Specified the type of information to be placed into the message signal unit or how the it will be processed.")
_CdsmrAddressResultOctet_Type = CdsmrResultOctet
_CdsmrAddressResultOctet_Object = MibTableColumn
cdsmrAddressResultOctet = _CdsmrAddressResultOctet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 8),
    _CdsmrAddressResultOctet_Type()
)
cdsmrAddressResultOctet.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrAddressResultOctet.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressResultOctet.setDescription("Information to be placed in the message signal unit based on the value specified by the cdsmrAddressResultType object. When the cdsmrAddressResultType object is set to 'group' or 'gt' this object will contain the string specifying output. For all other values the this object will not be used in the result processing and will have a length of zero. ")
_CdsmrAddressResultTransType_Type = CgsccpGttTransType
_CdsmrAddressResultTransType_Object = MibTableColumn
cdsmrAddressResultTransType = _CdsmrAddressResultTransType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 9),
    _CdsmrAddressResultTransType_Type()
)
cdsmrAddressResultTransType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrAddressResultTransType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressResultTransType.setDescription("The translation type specified within the address in the message signal unit. This object only applies when the cdsmrAddressResultType is set to 'gt' value and the 'tranType' bit is set in the cdsmrAddressResultParameters object.")


class _CdsmrAddressResultGti_Type(CgsccpGttGlobalTitleInd):
    """Custom type cdsmrAddressResultGti based on CgsccpGttGlobalTitleInd"""
    defaultValue = 0


_CdsmrAddressResultGti_Type.__name__ = "CgsccpGttGlobalTitleInd"
_CdsmrAddressResultGti_Object = MibTableColumn
cdsmrAddressResultGti = _CdsmrAddressResultGti_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 10),
    _CdsmrAddressResultGti_Type()
)
cdsmrAddressResultGti.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrAddressResultGti.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressResultGti.setDescription("The global title indicator value for the global tile address specified within the message signal unit. This object only applies when the cdsmrAddressResultType is set to 'gt' value.")
_CdsmrAddressResultNp_Type = CItpTcNumberingPlan
_CdsmrAddressResultNp_Object = MibTableColumn
cdsmrAddressResultNp = _CdsmrAddressResultNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 11),
    _CdsmrAddressResultNp_Type()
)
cdsmrAddressResultNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrAddressResultNp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressResultNp.setDescription("The numbering plan for the global tile address specified within the message signal unit. This object only applies when the cdsmrAddressResultType is set to 'gt' value.")
_CdsmrAddressResultNai_Type = CItpTcNAI
_CdsmrAddressResultNai_Object = MibTableColumn
cdsmrAddressResultNai = _CdsmrAddressResultNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 12),
    _CdsmrAddressResultNai_Type()
)
cdsmrAddressResultNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrAddressResultNai.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressResultNai.setDescription("The nature of specified address for the global tile address specified within the message signal unit. This object only applies when the cdsmrAddressResultType is set to 'gt' value.")
_CdsmrAddressResultPc_Type = CItpTcPointCode
_CdsmrAddressResultPc_Object = MibTableColumn
cdsmrAddressResultPc = _CdsmrAddressResultPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 13),
    _CdsmrAddressResultPc_Type()
)
cdsmrAddressResultPc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrAddressResultPc.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressResultPc.setDescription("The point-code to be place in the message signal unit. This object only applies when the cdsmrAddressResultType is set to 'pc' value.")
_CdsmrAddressResultSsn_Type = CItpTcSubSystemNumber
_CdsmrAddressResultSsn_Object = MibTableColumn
cdsmrAddressResultSsn = _CdsmrAddressResultSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 14),
    _CdsmrAddressResultSsn_Type()
)
cdsmrAddressResultSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrAddressResultSsn.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressResultSsn.setDescription("The subsystem number to be place in the message signal unit. This object only applies when the cdsmrAddressResultType is set to 'pcSsn' value.")
_CdsmrAddressResultRuleNumber_Type = CmlrId
_CdsmrAddressResultRuleNumber_Object = MibTableColumn
cdsmrAddressResultRuleNumber = _CdsmrAddressResultRuleNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 15),
    _CdsmrAddressResultRuleNumber_Type()
)
cdsmrAddressResultRuleNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrAddressResultRuleNumber.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressResultRuleNumber.setDescription("Processing continues with rule number specified by this object. This object only applies when the cdsmrAddressResultType is set to 'ruleNumber' value.")
_CdsmrAddressMatchCounts_Type = Counter32
_CdsmrAddressMatchCounts_Object = MibTableColumn
cdsmrAddressMatchCounts = _CdsmrAddressMatchCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 16),
    _CdsmrAddressMatchCounts_Type()
)
cdsmrAddressMatchCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrAddressMatchCounts.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressMatchCounts.setUnits("matches")
if mibBuilder.loadTexts:
    cdsmrAddressMatchCounts.setDescription("Count of the number of times address was matched. This counter is only incremented when rule matches.")
_CdsmrAddressRowStatus_Type = RowStatus
_CdsmrAddressRowStatus_Object = MibTableColumn
cdsmrAddressRowStatus = _CdsmrAddressRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 6, 1, 17),
    _CdsmrAddressRowStatus_Type()
)
cdsmrAddressRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrAddressRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrAddressRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cdsmrAddressTable following the RowStatus textual convention.")
_CdsmrRuleSetTable_Object = MibTable
cdsmrRuleSetTable = _CdsmrRuleSetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 7)
)
if mibBuilder.loadTexts:
    cdsmrRuleSetTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleSetTable.setDescription("A table that is used to specify attributes of an application-layer message to be matched and the resulting behavior for handling the message. Entries are added to this table via cdsmrRuleSetRowStatus in accordance with the RowStatus convention.")
_CdsmrRuleSetTableEntry_Object = MibTableRow
cdsmrRuleSetTableEntry = _CdsmrRuleSetTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 7, 1)
)
cdsmrRuleSetTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrRuleSetName"),
)
if mibBuilder.loadTexts:
    cdsmrRuleSetTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleSetTableEntry.setDescription("Each entry in this table represents a set of addresses used to perform non-standard routing of messages signalling units..")
_CdsmrRuleSetName_Type = CmlrRuleSetName
_CdsmrRuleSetName_Object = MibTableColumn
cdsmrRuleSetName = _CdsmrRuleSetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 7, 1, 1),
    _CdsmrRuleSetName_Type()
)
cdsmrRuleSetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsmrRuleSetName.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleSetName.setDescription("A name used to define a set rules used to transform traffic.")
_CdsmrRuleSetProtocol_Type = CmlrRuleProtocol
_CdsmrRuleSetProtocol_Object = MibTableColumn
cdsmrRuleSetProtocol = _CdsmrRuleSetProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 7, 1, 2),
    _CdsmrRuleSetProtocol_Type()
)
cdsmrRuleSetProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleSetProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleSetProtocol.setDescription("The object is used to establish a default protocol type for all rules within the rule set. If this object is set to 'none' will default to protocol specified by variant.")
_CdsmrRuleSetStartDateAndTime_Type = DateAndTime
_CdsmrRuleSetStartDateAndTime_Object = MibTableColumn
cdsmrRuleSetStartDateAndTime = _CdsmrRuleSetStartDateAndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 7, 1, 3),
    _CdsmrRuleSetStartDateAndTime_Type()
)
cdsmrRuleSetStartDateAndTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleSetStartDateAndTime.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleSetStartDateAndTime.setDescription("The local date and time when this trigger and sub-triggers will become active. When the value is null then the cdsmrInstStartDateAndTime does not apply. ")
_CdsmrRuleSetEndDateAndTime_Type = DateAndTime
_CdsmrRuleSetEndDateAndTime_Object = MibTableColumn
cdsmrRuleSetEndDateAndTime = _CdsmrRuleSetEndDateAndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 7, 1, 4),
    _CdsmrRuleSetEndDateAndTime_Type()
)
cdsmrRuleSetEndDateAndTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleSetEndDateAndTime.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleSetEndDateAndTime.setDescription("The local date and time this trigger and sub-triggers will become inactive. When the value is null then the cdsmrInstEndDateAndTime does not apply. ")
_CdsmrRuleSetRowStatus_Type = RowStatus
_CdsmrRuleSetRowStatus_Object = MibTableColumn
cdsmrRuleSetRowStatus = _CdsmrRuleSetRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 7, 1, 5),
    _CdsmrRuleSetRowStatus_Type()
)
cdsmrRuleSetRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleSetRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleSetRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cdsmrRuleSetTable following the RowStatus textual convention.")
_CdsmrRuleTable_Object = MibTable
cdsmrRuleTable = _CdsmrRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8)
)
if mibBuilder.loadTexts:
    cdsmrRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleTable.setDescription("A table that is used to specify attributes of an application-layer message to be matched and the resulting behavior for handling the message. Entries are added to this table via cdsmrRuleResultRowStatus in accordance with the RowStatus convention.")
_CdsmrRuleTableEntry_Object = MibTableRow
cdsmrRuleTableEntry = _CdsmrRuleTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1)
)
cdsmrRuleTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrRuleSetName"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrRuleNumber"),
)
if mibBuilder.loadTexts:
    cdsmrRuleTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleTableEntry.setDescription("Entries in this table are searched in the specified order defined by cdsmrRuleNumber object. ")
_CdsmrRuleNumber_Type = CmlrId
_CdsmrRuleNumber_Object = MibTableColumn
cdsmrRuleNumber = _CdsmrRuleNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 1),
    _CdsmrRuleNumber_Type()
)
cdsmrRuleNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsmrRuleNumber.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleNumber.setDescription("This object specifies the index for a list of secondary triggers specified per routing table. The trigger will be processed in ascending order.")


class _CdsmrRuleOperationType_Type(Integer32):
    """Custom type cdsmrRuleOperationType based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("all", 1),
          ("smdPp", 2),
          ("smsMo", 3),
          ("smsMt", 4),
          ("smsSri", 5),
          ("smsReg", 6),
          ("smsNot", 7),
          ("ucpSubmit", 8))
    )


_CdsmrRuleOperationType_Type.__name__ = "Integer32"
_CdsmrRuleOperationType_Object = MibTableColumn
cdsmrRuleOperationType = _CdsmrRuleOperationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 2),
    _CdsmrRuleOperationType_Type()
)
cdsmrRuleOperationType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOperationType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOperationType.setDescription("The list of possible operation types. 'all' - All operations types. 'smdPp' - ANSI-41 Short message service delivery point to point. 'smsMo' - GSM-MAP Short message service mobile originated request. 'smsMt' - GSM-MAP Short message service mobile terminated request. 'smsSri' - GSM-MAP send routing info for short message. 'smsReg' - ANSI-41 Short message service request. 'smsNot' - ANSI-41 Short message service notification request 'ucpSubmit' - Match UCP Submit Short Message requests")


class _CdsmrRuleCdrServiceQueue_Type(Integer32):
    """Custom type cdsmrRuleCdrServiceQueue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("available", 1),
          ("congested", 2),
          ("unavailable", 3))
    )


_CdsmrRuleCdrServiceQueue_Type.__name__ = "Integer32"
_CdsmrRuleCdrServiceQueue_Object = MibTableColumn
cdsmrRuleCdrServiceQueue = _CdsmrRuleCdrServiceQueue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 3),
    _CdsmrRuleCdrServiceQueue_Type()
)
cdsmrRuleCdrServiceQueue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleCdrServiceQueue.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleCdrServiceQueue.setDescription("Protocol used to examine message. 'none' : CDR Service queue not specified. 'available' : Matches when CDR service queue is available. 'congested' : Matches when CDR service queue is congested. 'unavailable': Matches when CDR service queue is unavailable. ")


class _CdsmrRuleInputParameters_Type(Bits):
    """Custom type cdsmrRuleInputParameters based on Bits"""
    namedValues = NamedValues(
        *(("cdrService", 0),
          ("destPort", 1),
          ("destSmeGta", 2),
          ("destSmeExact", 3),
          ("destSmeNai", 4),
          ("destSmeNp", 5),
          ("destSmeImsi", 6),
          ("destSmeMin", 7),
          ("destSmeMinDigits", 8),
          ("destSmeMaxDigits", 9),
          ("destSmeTable", 10),
          ("destSmeTableLoc", 11),
          ("destSmeTableImsi", 12),
          ("destSmeTableMin", 13),
          ("destSmeTableNai", 14),
          ("destSmeTableNp", 15),
          ("destSmscGta", 16),
          ("destSmscExact", 17),
          ("destSmscNai", 18),
          ("destSmscNp", 19),
          ("destSmscMinDigits", 20),
          ("destSmscMaxDigits", 21),
          ("origImsiGta", 22),
          ("origImsiExact", 23),
          ("origImsiUnknown", 24),
          ("origImsiNai", 25),
          ("origImsiNp", 26),
          ("origImsiMinDigits", 27),
          ("origImsiMaxDigits", 28),
          ("origImsiTable", 29),
          ("origImsiTableLoc", 30),
          ("origSmeGta", 31),
          ("origSmeExact", 32),
          ("origSmeNai", 33),
          ("origSmeNp", 34),
          ("origSmeMinDigits", 35),
          ("origSmeMaxDigits", 36),
          ("origSmeTable", 37),
          ("origSmeTableLoc", 38),
          ("origSmeTableNai", 39),
          ("origSmeTableNp", 40),
          ("origSmscGta", 41),
          ("origSmscExact", 42),
          ("origSmscNai", 43),
          ("origSmscNp", 44),
          ("origSmscMinDigits", 45),
          ("origSmscMaxDigits", 46),
          ("origSmscTable", 47),
          ("origSmscTableLoc", 48),
          ("origSmscTableNai", 49),
          ("origSmscTableNp", 50),
          ("pid", 51),
          ("tid", 52),
          ("default", 53))
    )

_CdsmrRuleInputParameters_Type.__name__ = "Bits"
_CdsmrRuleInputParameters_Object = MibTableColumn
cdsmrRuleInputParameters = _CdsmrRuleInputParameters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 4),
    _CdsmrRuleInputParameters_Type()
)
cdsmrRuleInputParameters.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleInputParameters.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleInputParameters.setDescription("Many of the parameter used in the processing of rules have default values. These values are determined by a combination of variant and operation type. This object will be provide information which parameter has been specified as follows. 'cdrService' : Indicates that CDR service queue parameter is specified in cdsmrRuleCdrServiceQueue 'destPort' : Indicates that the destination Port number is specified in the cdsmrRuleDestPort object. 'destSmeGta' : Indicates that a global title address is specified in the cdsmrRuleDestSmeGta object. 'destSmeExact': Indicates that the cdsmrRuleDestSmeGta address must be an exact match. 'destSmeNai' : Indicates that the nature of specified address is specified in the cdsmrRuleDestSmeNai object. 'destSmeNp' : Indicates that the numbering plan is specified in the cdsmrRuleDestSmeNp object. 'destSmeImsi' : Indicates that the address specified in the International Mobile Subscriber Identification address. This indicator applies to the cdsmrRuleDestSmeGta object. 'destSmeMin' : Indicates that the address specified in the Mobile Identification Number. This indicator applies to the cdsmrRuleDestSmeGta object. 'destSmeMinDigits' : Minimum number global title address digits specified in the cdsmrRuleDestSmeGta object using the cdsmrRuleDestSmeMinDigits object. 'destSmeMaxDigits' : Maximum number global title address digits specified in the cdsmrRuleDestSmeGta object using the cdsmrRuleDestSmeMaxDigits object. 'destSmeTable' : A table of destination short message entity addresses. The name of the table is specified in the cdsmrRuleDestSmeTable object. 'destSmeTableLoc' : Specifies the location of the address table as follows. 'true' - The name specified in the cdsmrRuleDestSmeTable object exists in the cdsmrAddressTable table. 'false' - The name specified in the cdsmrRuleDestSmeTable object exists in the cmlrAddressTableEntry table from the CISCO-ITP-MLR-MIB. 'destSmeTableImsi' : Indicates that the addresses specified in the cdsmrRuleDestSmeTable are International Mobile Subscriber Identification addresses. 'destSmeTableNai' : Indicates that the all nature of specified address is specified in the cdsmrRuleDestSmeTableNai object. 'destSmeTableNp' : Indicates that the numbering plan is specified in the cdsmrRuleDestSmeTableNp object. 'destSmscGta' : Indicates that a global title address is specified in the cdsmrRuleDestSmscGta object. 'destSmscExact' : Indicates that the cdsmrRuleDestSmscGta address must be an exact match. 'destSmscNai' : Indicates that the nature of specified address is specified in the cdsmrRuleDestSmscNai object. 'destSmscNp' : Indicates that the numbering plan is specified in the cdsmrRuleDestSmscNp object. 'destSmscMinDigits' : Minimum number global title address digits specified in the cdsmrRuleDestSmscGta object using the cdsmrRuleDestSmscMinDigits object. 'destSmscMaxDigits' : Maximum number global title address digits specified in the cdsmrRuleDestSmscGta object using the cdsmrRuleDestSmscMaxDigits object. 'origImsiGta' : Indicates that a global title address is specified in the cdsmrRuleDestSmeGta object. 'origImsiExact' : Indicates that the cdsmrRuleDestSmeGta address must be an exact match. 'origImsiUnknown' : Indicates that the rule can match when packets do not contain the orgination IMSI address. That is, when the address is unknown or unspecified. The IMSI address is only specified in map version 3. Therefore, the packets using version 1 or 2 when match when this parameter is specified. 'origImsiNai' : Indicates that the nature of specified address is specified in the cdsmrRuleDestSmeNai object. 'origImsiNp' : Indicates that the numbering plan is specified in the cdsmrRuleDestSmeNp object. 'origImsiMinDigits' : Minimum number global title address digits specified in the cdsmrRuleOrigImsiGta object using the cdsmrRuleOrigImsiMinDigits object. 'origImsiMaxDigits' : Maximum number global title address digits specified in the cdsmrRuleOrigImsiGta object using the cdsmrRuleOrigImsiMaxDigits object. 'origImsiTable' : A table of orgination IMSI addresses. The name of the table is specified in the cdsmrRuleOrigImsiTable object. 'origImsiTableLoc' : Specifies the location of the address table as follows. 'true' - The name specified in the cdsmrRuleOrigImsiTable object exists in the cdsmrAddressTable table. 'false' - The name specified in the cdsmrRuleOrigImsiTable object exists in the cmlrAddressTableEntry table from the CISCO-ITP-MLR-MIB. 'origSmeGta' : Indicates that a global title address is specified in the cdsmrRuleOrigSmeGta object. 'origSmeExact': Indicates that the cdsmrRuleOrigSmeGta address must be an exact match. 'origSmeNai' : Indicates that the nature of specified address is specified in the cdsmrRuleOrigSmeNai object. 'origSmeNp' : Indicates that the numbering plan is specified in the cdsmrRuleOrigSmeNp object. 'origSmeMinDigits' : Minimum number global title address digits specified in the cdsmrRuleOrigSmeGta object using the cdsmrRuleOrigSmeMinDigits object. 'origSmeMaxDigits' : Maximum number global title address digits specified in the cdsmrRuleOrigSmeGta object using the cdsmrRuleOrigSmeMaxDigits object. 'origSmeTable': A table of origination short message entity addresses. The name of the table is specified in the cdsmrRuleOrigSmeTable object. 'origSmeTableLoc': : Specifies the location of the address table as follows. 'true' - The name specified in the cdsmrRuleOrigSmeTable object exists in the cdsmrAddressTable table. 'false' - The name specified in the cdsmrRuleOrigSmeTable object exists in the cmlrAddressTableEntry table from the CISCO-ITP-MLR-MIB. 'origSmeTableNai' : Indicates that the all nature of specified address is specified in the cdsmrRuleOrigSmeTableNai object. 'origSmeTableNp' : Indicates that the numbering plan is specified in the cdsmrRuleOrigSmeTableNp object. 'origSmscGta' : Indicates that a global title address is specified in the cdsmrRuleOrigSmscGta object. 'origSmscExact':Indicates that the cdsmrRuleOrigSmeGta address must be an exact match. 'origSmscNai' : Indicates that the nature of specified address is specified in the cdsmrRuleOrigSmscNai object. 'origSmscNp' : Indicates that the numbering plan is specified in the cdsmrRuleOrigSmscNp object. 'origSmscMinDigits' : Minimum number global title address digits specified in the cdsmrRuleOrigSmscGta object using the cdsmrRuleOrigSmscMinDigits object. 'origSmscMaxDigits' : Maximum number global title address digits specified in the cdsmrRuleOrigSmscGta object using the cdsmrRuleOrigSmscMaxDigits object. 'origSmscTable' : A table of Short Message Service Center addresses. The name of the table is specified in the cdsmrRuleOrigSmscTable object. 'origSmscTableLoc' : Specifies the location of the address table as follows. 'true' - The name specified in the cdsmrRuleOrigSmscTable object exists in the cdsmrAddressTable table. 'false' - The name specified in the cdsmrRuleOrigSmscTable object exists in the cmlrAddressTableEntry table from the CISCO-ITP-MLR-MIB. 'origSmscTableNai' : Indicates that the all nature of specified address is specified in the cdsmrRuleOrigSmscTableNai object. 'origSmscTableNp' : Indicates that the numbering plan is specified in the cdsmrRuleOrigSmscTableNp object. 'pid' : Indicates that the Protocol Identifier has been specified in the cdsmrRuleProtocolId object. 'tid' : Indicates that the Teleservice Identifier has been specified in the cdsmrRuleTeleserviceId object. ")


class _CdsmrRuleDestPort_Type(Unsigned32):
    """Custom type cdsmrRuleDestPort based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdsmrRuleDestPort_Type.__name__ = "Unsigned32"
_CdsmrRuleDestPort_Object = MibTableColumn
cdsmrRuleDestPort = _CdsmrRuleDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 5),
    _CdsmrRuleDestPort_Type()
)
cdsmrRuleDestPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestPort.setDescription("A destination application port number. The value of the port number maps to the values specified in the User Data Header (UDH) of the SMS message. This object only applies when the 'destPort' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmeGta_Type = CItpTcGtaLongDisplay
_CdsmrRuleDestSmeGta_Object = MibTableColumn
cdsmrRuleDestSmeGta = _CdsmrRuleDestSmeGta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 6),
    _CdsmrRuleDestSmeGta_Type()
)
cdsmrRuleDestSmeGta.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeGta.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeGta.setDescription("The destination short message entity global title address. When the length of the global title address is zero it specified a wildcard match and all global title will match GTA clause of rule. This object only applies when the 'destSmeGta' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmeNai_Type = CItpTcNAI
_CdsmrRuleDestSmeNai_Object = MibTableColumn
cdsmrRuleDestSmeNai = _CdsmrRuleDestSmeNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 7),
    _CdsmrRuleDestSmeNai_Type()
)
cdsmrRuleDestSmeNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeNai.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeNai.setDescription("The nature of specified address for the destination short message entity global title address specified within the message signal unit. This object only applies when the 'destSmeNai' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmeNp_Type = CItpTcNumberingPlan
_CdsmrRuleDestSmeNp_Object = MibTableColumn
cdsmrRuleDestSmeNp = _CdsmrRuleDestSmeNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 8),
    _CdsmrRuleDestSmeNp_Type()
)
cdsmrRuleDestSmeNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeNp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeNp.setDescription("The numbering plan for the destination short message entity global title address specified within the message signal unit. This object only applies when the 'destSmeNp' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmeMinDigits_Type = CdsmrMinimumDigits
_CdsmrRuleDestSmeMinDigits_Object = MibTableColumn
cdsmrRuleDestSmeMinDigits = _CdsmrRuleDestSmeMinDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 9),
    _CdsmrRuleDestSmeMinDigits_Type()
)
cdsmrRuleDestSmeMinDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeMinDigits.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeMinDigits.setDescription("Specifies the minimum number of digits that the global title address specified by the cdsmrRuleDestSmeGta object can contain for rule to match. This object only applies when the 'destSmeMinDigits' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmeMaxDigits_Type = CdsmrMaximumDigits
_CdsmrRuleDestSmeMaxDigits_Object = MibTableColumn
cdsmrRuleDestSmeMaxDigits = _CdsmrRuleDestSmeMaxDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 10),
    _CdsmrRuleDestSmeMaxDigits_Type()
)
cdsmrRuleDestSmeMaxDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeMaxDigits.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeMaxDigits.setDescription("Specifies the maximum number of digits that the global title address specified by the cdsmrRuleDestSmeGta object can contain for rule to match. This object only applies when the 'destSmeMaxDigits' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmeTable_Type = CmlrName
_CdsmrRuleDestSmeTable_Object = MibTableColumn
cdsmrRuleDestSmeTable = _CdsmrRuleDestSmeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 11),
    _CdsmrRuleDestSmeTable_Type()
)
cdsmrRuleDestSmeTable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeTable.setDescription("The name of the entry in the cdsmrAddressTable that will be searched for matches. The table will be search for the following types of addresses based on values set in the cdsmrRuleInputParameters object. This object only applies when the 'destSmeTable' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmeTableNai_Type = CItpTcNAI
_CdsmrRuleDestSmeTableNai_Object = MibTableColumn
cdsmrRuleDestSmeTableNai = _CdsmrRuleDestSmeTableNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 12),
    _CdsmrRuleDestSmeTableNai_Type()
)
cdsmrRuleDestSmeTableNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeTableNai.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeTableNai.setDescription("The nature of specified address for the global tile address specified within the message signal unit. This object only applies when the 'destSmeTableNai' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmeTableNp_Type = CItpTcNumberingPlan
_CdsmrRuleDestSmeTableNp_Object = MibTableColumn
cdsmrRuleDestSmeTableNp = _CdsmrRuleDestSmeTableNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 13),
    _CdsmrRuleDestSmeTableNp_Type()
)
cdsmrRuleDestSmeTableNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeTableNp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmeTableNp.setDescription("The numbering plan for the destination short message service center global title address specified within the message signal unit. This object only applies when the 'destSmeTableNp' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmscGta_Type = CItpTcGtaLongDisplay
_CdsmrRuleDestSmscGta_Object = MibTableColumn
cdsmrRuleDestSmscGta = _CdsmrRuleDestSmscGta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 14),
    _CdsmrRuleDestSmscGta_Type()
)
cdsmrRuleDestSmscGta.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmscGta.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmscGta.setDescription("The destination short message service center global title address. When the length of the global title address is zero it specified a wildcard match and all global title will match GTA clause of rule. This object only applies when the 'destSmscGta' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmscNai_Type = CItpTcNAI
_CdsmrRuleDestSmscNai_Object = MibTableColumn
cdsmrRuleDestSmscNai = _CdsmrRuleDestSmscNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 15),
    _CdsmrRuleDestSmscNai_Type()
)
cdsmrRuleDestSmscNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmscNai.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmscNai.setDescription("The nature of specified address for the destination short message service center global title address specified within the message signal unit. This object only applies when the 'destSmscNai' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmscNp_Type = CItpTcNumberingPlan
_CdsmrRuleDestSmscNp_Object = MibTableColumn
cdsmrRuleDestSmscNp = _CdsmrRuleDestSmscNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 16),
    _CdsmrRuleDestSmscNp_Type()
)
cdsmrRuleDestSmscNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmscNp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmscNp.setDescription("The numbering plan for the destination short message service center global title address specified within the message signal unit. This object only applies when the 'destSmscNp' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmscMinDigits_Type = CdsmrMinimumDigits
_CdsmrRuleDestSmscMinDigits_Object = MibTableColumn
cdsmrRuleDestSmscMinDigits = _CdsmrRuleDestSmscMinDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 17),
    _CdsmrRuleDestSmscMinDigits_Type()
)
cdsmrRuleDestSmscMinDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmscMinDigits.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmscMinDigits.setDescription("Specifies the minimum number of digits that the global title address specified by the cdsmrRuleDestSmscGta object can contain for rule to match. This object only applies when the 'destSmscMinDigits' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleDestSmscMaxDigits_Type = CdsmrMaximumDigits
_CdsmrRuleDestSmscMaxDigits_Object = MibTableColumn
cdsmrRuleDestSmscMaxDigits = _CdsmrRuleDestSmscMaxDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 18),
    _CdsmrRuleDestSmscMaxDigits_Type()
)
cdsmrRuleDestSmscMaxDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmscMaxDigits.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleDestSmscMaxDigits.setDescription("Specifies the maximum number of digits that the global title address specified by the cdsmrRuleDestSmscGta object can contain for rule to match. This object only applies when the 'destSmscMaxDigits' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigImsiGta_Type = CItpTcGtaLongDisplay
_CdsmrRuleOrigImsiGta_Object = MibTableColumn
cdsmrRuleOrigImsiGta = _CdsmrRuleOrigImsiGta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 19),
    _CdsmrRuleOrigImsiGta_Type()
)
cdsmrRuleOrigImsiGta.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigImsiGta.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigImsiGta.setDescription("The origination short message entity global title address. When the length of the global title address is zero it specified a wildcard match and all global title will match GTA clause of rule. This object only applies when the 'origImsiGta' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigImsiNai_Type = CItpTcNAI
_CdsmrRuleOrigImsiNai_Object = MibTableColumn
cdsmrRuleOrigImsiNai = _CdsmrRuleOrigImsiNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 20),
    _CdsmrRuleOrigImsiNai_Type()
)
cdsmrRuleOrigImsiNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigImsiNai.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigImsiNai.setDescription("The nature of specified address for the origination short message entity global title address specified within the message signal unit. This object only applies when the 'origImsiNai' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigImsiNp_Type = CItpTcNumberingPlan
_CdsmrRuleOrigImsiNp_Object = MibTableColumn
cdsmrRuleOrigImsiNp = _CdsmrRuleOrigImsiNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 21),
    _CdsmrRuleOrigImsiNp_Type()
)
cdsmrRuleOrigImsiNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigImsiNp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigImsiNp.setDescription("The numbering plan for the origination short message entity global title address specified within the message signal unit. This object only applies when the 'origImsiNp' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigImsiMinDigits_Type = CdsmrMinimumDigits
_CdsmrRuleOrigImsiMinDigits_Object = MibTableColumn
cdsmrRuleOrigImsiMinDigits = _CdsmrRuleOrigImsiMinDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 22),
    _CdsmrRuleOrigImsiMinDigits_Type()
)
cdsmrRuleOrigImsiMinDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigImsiMinDigits.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigImsiMinDigits.setDescription("Specifies the minimum number of digits that the global title address specified by the cdsmrRuleOrigImsiGta object can contain for rule to match. This object only applies when the 'origImsiMinDigits' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigImsiMaxDigits_Type = CdsmrMaximumDigits
_CdsmrRuleOrigImsiMaxDigits_Object = MibTableColumn
cdsmrRuleOrigImsiMaxDigits = _CdsmrRuleOrigImsiMaxDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 23),
    _CdsmrRuleOrigImsiMaxDigits_Type()
)
cdsmrRuleOrigImsiMaxDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigImsiMaxDigits.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigImsiMaxDigits.setDescription("Specifies the maximum number of digits that the global title address specified by the cdsmrRuleOrigImsiGta object can contain for rule to match. This object only applies when the 'origImsiMaxDigits' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigImsiTable_Type = CmlrName
_CdsmrRuleOrigImsiTable_Object = MibTableColumn
cdsmrRuleOrigImsiTable = _CdsmrRuleOrigImsiTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 24),
    _CdsmrRuleOrigImsiTable_Type()
)
cdsmrRuleOrigImsiTable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigImsiTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigImsiTable.setDescription("The name of the entry in the cdsmrAddressTable that will be searched for matches. The table will be search for the following types of addresses based on values set in the cdsmrRuleInputParameters object. This object only applies when the 'origImsiTable' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmeGta_Type = CItpTcGtaLongDisplay
_CdsmrRuleOrigSmeGta_Object = MibTableColumn
cdsmrRuleOrigSmeGta = _CdsmrRuleOrigSmeGta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 25),
    _CdsmrRuleOrigSmeGta_Type()
)
cdsmrRuleOrigSmeGta.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeGta.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeGta.setDescription("The origination short message entity global title address. When the length of the global title address is zero it specified a wildcard match and all global title will match GTA clause of rule. This object only applies when the 'origSmeGta' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmeNai_Type = CItpTcNAI
_CdsmrRuleOrigSmeNai_Object = MibTableColumn
cdsmrRuleOrigSmeNai = _CdsmrRuleOrigSmeNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 26),
    _CdsmrRuleOrigSmeNai_Type()
)
cdsmrRuleOrigSmeNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeNai.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeNai.setDescription("The nature of specified address for the origination short message entity global title address specified within the message signal unit. This object only applies when the 'origSmeNai' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmeNp_Type = CItpTcNumberingPlan
_CdsmrRuleOrigSmeNp_Object = MibTableColumn
cdsmrRuleOrigSmeNp = _CdsmrRuleOrigSmeNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 27),
    _CdsmrRuleOrigSmeNp_Type()
)
cdsmrRuleOrigSmeNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeNp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeNp.setDescription("The numbering plan for the origination short message entity global title address specified within the message signal unit. This object only applies when the 'origSmeNp' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmeMinDigits_Type = CdsmrMinimumDigits
_CdsmrRuleOrigSmeMinDigits_Object = MibTableColumn
cdsmrRuleOrigSmeMinDigits = _CdsmrRuleOrigSmeMinDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 28),
    _CdsmrRuleOrigSmeMinDigits_Type()
)
cdsmrRuleOrigSmeMinDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeMinDigits.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeMinDigits.setDescription("Specifies the minimum number of digits that the global title address specified by the cdsmrRuleOrigSmeGta object can contain for rule to match. This object only applies when the 'origSmeMinDigits' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmeMaxDigits_Type = CdsmrMaximumDigits
_CdsmrRuleOrigSmeMaxDigits_Object = MibTableColumn
cdsmrRuleOrigSmeMaxDigits = _CdsmrRuleOrigSmeMaxDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 29),
    _CdsmrRuleOrigSmeMaxDigits_Type()
)
cdsmrRuleOrigSmeMaxDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeMaxDigits.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeMaxDigits.setDescription("Specifies the maximum number of digits that the global title address specified by the cdsmrRuleOrigSmeGta can contain for rule to match. This object only applies when the 'origSmeMaxDigits' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmeTable_Type = CmlrName
_CdsmrRuleOrigSmeTable_Object = MibTableColumn
cdsmrRuleOrigSmeTable = _CdsmrRuleOrigSmeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 30),
    _CdsmrRuleOrigSmeTable_Type()
)
cdsmrRuleOrigSmeTable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeTable.setDescription("The name of the entry in the cdsmrAddressTable that will be searched for matches. The table will be search for the following types of addresses based on values set in the cdsmrRuleInputParameters object. This object only applies when the 'origSmeTable' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmeTableNai_Type = CItpTcNAI
_CdsmrRuleOrigSmeTableNai_Object = MibTableColumn
cdsmrRuleOrigSmeTableNai = _CdsmrRuleOrigSmeTableNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 31),
    _CdsmrRuleOrigSmeTableNai_Type()
)
cdsmrRuleOrigSmeTableNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeTableNai.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeTableNai.setDescription("The nature of specified address for the global tile address specified within the message signal unit. This object only applies when the 'origSmeTableNai' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmeTableNp_Type = CItpTcNumberingPlan
_CdsmrRuleOrigSmeTableNp_Object = MibTableColumn
cdsmrRuleOrigSmeTableNp = _CdsmrRuleOrigSmeTableNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 32),
    _CdsmrRuleOrigSmeTableNp_Type()
)
cdsmrRuleOrigSmeTableNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeTableNp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmeTableNp.setDescription("The numbering plan for the destination short message service center global title address specified within the message signal unit. This object only applies when the 'origSmeTableNp' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmscGta_Type = CItpTcGtaLongDisplay
_CdsmrRuleOrigSmscGta_Object = MibTableColumn
cdsmrRuleOrigSmscGta = _CdsmrRuleOrigSmscGta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 33),
    _CdsmrRuleOrigSmscGta_Type()
)
cdsmrRuleOrigSmscGta.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscGta.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscGta.setDescription("The origination short message service center global title address. When the length of the global title address is zero it specified a wildcard match and all global title will match GTA clause of rule. This object only applies when the 'origSmscGta' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmscNai_Type = CItpTcNAI
_CdsmrRuleOrigSmscNai_Object = MibTableColumn
cdsmrRuleOrigSmscNai = _CdsmrRuleOrigSmscNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 34),
    _CdsmrRuleOrigSmscNai_Type()
)
cdsmrRuleOrigSmscNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscNai.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscNai.setDescription("The nature of specified address for the origination short message service center global title address specified within the message signal unit. This object only applies when the 'origSmscNai' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmscNp_Type = CItpTcNumberingPlan
_CdsmrRuleOrigSmscNp_Object = MibTableColumn
cdsmrRuleOrigSmscNp = _CdsmrRuleOrigSmscNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 35),
    _CdsmrRuleOrigSmscNp_Type()
)
cdsmrRuleOrigSmscNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscNp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscNp.setDescription("The numbering plan for the origination short message service center global title address specified within the message signal unit. This object only applies when the 'origSmscNp' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmscMinDigits_Type = CdsmrMinimumDigits
_CdsmrRuleOrigSmscMinDigits_Object = MibTableColumn
cdsmrRuleOrigSmscMinDigits = _CdsmrRuleOrigSmscMinDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 36),
    _CdsmrRuleOrigSmscMinDigits_Type()
)
cdsmrRuleOrigSmscMinDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscMinDigits.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscMinDigits.setDescription("Specifies the minimum number of digits that the global title address specified by the cdsmrRuleOrigSmscGta object can contain for rule to match. This object only applies when the 'origSmscMinDigits' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmscMaxDigits_Type = CdsmrMaximumDigits
_CdsmrRuleOrigSmscMaxDigits_Object = MibTableColumn
cdsmrRuleOrigSmscMaxDigits = _CdsmrRuleOrigSmscMaxDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 37),
    _CdsmrRuleOrigSmscMaxDigits_Type()
)
cdsmrRuleOrigSmscMaxDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscMaxDigits.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscMaxDigits.setDescription("Specifies the maximum number of digits that the global title address specified by the cdsmrRuleOrigSmscGta object can contain for rule to match. This object only applies when the 'origSmscMaxDigits' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmscTable_Type = CmlrName
_CdsmrRuleOrigSmscTable_Object = MibTableColumn
cdsmrRuleOrigSmscTable = _CdsmrRuleOrigSmscTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 38),
    _CdsmrRuleOrigSmscTable_Type()
)
cdsmrRuleOrigSmscTable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscTable.setDescription("The name of the entry in the cdsmrAddressTable that will be searched for matches. The table will be search for the following types of addresses based on values set in the cdsmrRuleInputParameters object. This object only applies when the 'origSmscTable' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmscTableNai_Type = CItpTcNAI
_CdsmrRuleOrigSmscTableNai_Object = MibTableColumn
cdsmrRuleOrigSmscTableNai = _CdsmrRuleOrigSmscTableNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 39),
    _CdsmrRuleOrigSmscTableNai_Type()
)
cdsmrRuleOrigSmscTableNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscTableNai.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscTableNai.setDescription("The nature of specified address for the global tile address specified within the message signal unit. This object only applies when the 'origSmscTableNai' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleOrigSmscTableNp_Type = CItpTcNumberingPlan
_CdsmrRuleOrigSmscTableNp_Object = MibTableColumn
cdsmrRuleOrigSmscTableNp = _CdsmrRuleOrigSmscTableNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 40),
    _CdsmrRuleOrigSmscTableNp_Type()
)
cdsmrRuleOrigSmscTableNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscTableNp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleOrigSmscTableNp.setDescription("The numbering plan for the destination short message service center global title address specified within the message signal unit. This object only applies when the 'origSmscTableNp' bit is set in the cdsmrRuleInputParameters object.")


class _CdsmrRuleProtocolId_Type(Unsigned32):
    """Custom type cdsmrRuleProtocolId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CdsmrRuleProtocolId_Type.__name__ = "Unsigned32"
_CdsmrRuleProtocolId_Object = MibTableColumn
cdsmrRuleProtocolId = _CdsmrRuleProtocolId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 41),
    _CdsmrRuleProtocolId_Type()
)
cdsmrRuleProtocolId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleProtocolId.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleProtocolId.setDescription("The protocol identifier value used for the 'smsMo and 'smsMt' operations specified by the cdsmrRuleParmsOperationType object. The value of the cdsmrRuleParmsMatchPid object maps to the values specified for the TP-PID SMS parameter. This object only applies when the 'pid' bit is set in the cdsmrRuleInputParameters object.")


class _CdsmrRuleTeleserviceId_Type(Unsigned32):
    """Custom type cdsmrRuleTeleserviceId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdsmrRuleTeleserviceId_Type.__name__ = "Unsigned32"
_CdsmrRuleTeleserviceId_Object = MibTableColumn
cdsmrRuleTeleserviceId = _CdsmrRuleTeleserviceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 42),
    _CdsmrRuleTeleserviceId_Type()
)
cdsmrRuleTeleserviceId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleTeleserviceId.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleTeleserviceId.setDescription("The Teleservice identifier value for the following types of operations specified by the cdsmrRuleParmsOperationType object. 'smdPp' 'smsMo' 'smsMt' 'smsNotify' The value of the cdsmrRuleParmsMatchTid object maps to the values specified for the SMS_TeleserviceIdentifier parameter in ANSI-41. This object only applies when the 'tid' bit is set in the cdsmrRuleInputParameters object.")
_CdsmrRuleResultParameters_Type = CdsmrResultParameters
_CdsmrRuleResultParameters_Object = MibTableColumn
cdsmrRuleResultParameters = _CdsmrRuleResultParameters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 43),
    _CdsmrRuleResultParameters_Type()
)
cdsmrRuleResultParameters.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleResultParameters.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleResultParameters.setDescription("Many of the parameter used in the processing of rules have default values. These values are determined by a combination of variant and operation type. This object will be provide information on which parameter have been specified as follows. 'network' : cdsmrRuleSetResultNetwork 'octet' : cdsmrRuleSetResultOctet 'tranType' : cdsmrRuleResultTransType 'gti' : cdsmrRuleResultGti 'np' : cdsmrRuleResultNp 'nai' : cdsmrRuleResultNai 'pc' : cdsmrRuleResultPc 'ssn' : cdsmrRuleResultSsn 'ruleNumber': cdsmrRuleResultRuleNumber")
_CdsmrRuleResultNetwork_Type = CItpTcNetworkName
_CdsmrRuleResultNetwork_Object = MibTableColumn
cdsmrRuleResultNetwork = _CdsmrRuleResultNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 44),
    _CdsmrRuleResultNetwork_Type()
)
cdsmrRuleResultNetwork.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleResultNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleResultNetwork.setDescription("The network name is used to indicate the network in which the result operation will be performed.")
_CdsmrRuleResultType_Type = CdsmrResultType
_CdsmrRuleResultType_Object = MibTableColumn
cdsmrRuleResultType = _CdsmrRuleResultType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 45),
    _CdsmrRuleResultType_Type()
)
cdsmrRuleResultType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleResultType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleResultType.setDescription("Specified the type of information to be placed into the message signal unit or how the it will be processed.")
_CdsmrRuleResultOctet_Type = CdsmrResultOctet
_CdsmrRuleResultOctet_Object = MibTableColumn
cdsmrRuleResultOctet = _CdsmrRuleResultOctet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 46),
    _CdsmrRuleResultOctet_Type()
)
cdsmrRuleResultOctet.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleResultOctet.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleResultOctet.setDescription("Information to be placed in the message signal unit based on the value specified by the cdsmrRuleSetResultType object. When the cdsmrRuleSetResultType object is set to 'pc' or 'none' this object will not be used in the result processing and will have a length of zero.")
_CdsmrRuleResultTransType_Type = CgsccpGttTransType
_CdsmrRuleResultTransType_Object = MibTableColumn
cdsmrRuleResultTransType = _CdsmrRuleResultTransType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 47),
    _CdsmrRuleResultTransType_Type()
)
cdsmrRuleResultTransType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleResultTransType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleResultTransType.setDescription("The translation type specified within the address in the message signal unit. This object only applies when the cdsmrRuleSetResultType is set to 'gt' value.")
_CdsmrRuleResultGti_Type = CgsccpGttGlobalTitleInd
_CdsmrRuleResultGti_Object = MibTableColumn
cdsmrRuleResultGti = _CdsmrRuleResultGti_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 48),
    _CdsmrRuleResultGti_Type()
)
cdsmrRuleResultGti.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleResultGti.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleResultGti.setDescription("The global title indicator value for the global tile address specified within the message signal unit. This object only applies when the cdsmrRuleSetResultType is set to 'gt' value.")
_CdsmrRuleResultNp_Type = CItpTcNumberingPlan
_CdsmrRuleResultNp_Object = MibTableColumn
cdsmrRuleResultNp = _CdsmrRuleResultNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 49),
    _CdsmrRuleResultNp_Type()
)
cdsmrRuleResultNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleResultNp.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleResultNp.setDescription("The numbering plan for the global tile address specified within the message signal unit. This object only applies when the cdsmrRuleSetResultType is set to 'gt' value.")
_CdsmrRuleResultNai_Type = CItpTcNAI
_CdsmrRuleResultNai_Object = MibTableColumn
cdsmrRuleResultNai = _CdsmrRuleResultNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 50),
    _CdsmrRuleResultNai_Type()
)
cdsmrRuleResultNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleResultNai.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleResultNai.setDescription("The nature of specified address for the global tile address specified within the message signal unit. This object only applies when the cdsmrRuleSetResultType is set to 'gt' value.")
_CdsmrRuleResultPc_Type = CItpTcPointCode
_CdsmrRuleResultPc_Object = MibTableColumn
cdsmrRuleResultPc = _CdsmrRuleResultPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 51),
    _CdsmrRuleResultPc_Type()
)
cdsmrRuleResultPc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleResultPc.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleResultPc.setDescription("The point-code to be place in the message signal unit. This object only applies when the cdsmrRuleResultType is set to 'pc' value.")
_CdsmrRuleResultSsn_Type = CItpTcSubSystemNumber
_CdsmrRuleResultSsn_Object = MibTableColumn
cdsmrRuleResultSsn = _CdsmrRuleResultSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 52),
    _CdsmrRuleResultSsn_Type()
)
cdsmrRuleResultSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleResultSsn.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleResultSsn.setDescription("The subsystem number to be place in the message signal unit. This object only applies when the cdsmrRuleResultType is set to 'ssn' value.")
_CdsmrRuleResultRuleNumber_Type = CmlrId
_CdsmrRuleResultRuleNumber_Object = MibTableColumn
cdsmrRuleResultRuleNumber = _CdsmrRuleResultRuleNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 53),
    _CdsmrRuleResultRuleNumber_Type()
)
cdsmrRuleResultRuleNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleResultRuleNumber.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleResultRuleNumber.setDescription("This object specifies the next rule to execute when rule matches. The specified rule number must be greater than current rule.")
_CdsmrRuleResultRowStatus_Type = RowStatus
_CdsmrRuleResultRowStatus_Object = MibTableColumn
cdsmrRuleResultRowStatus = _CdsmrRuleResultRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 8, 1, 54),
    _CdsmrRuleResultRowStatus_Type()
)
cdsmrRuleResultRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrRuleResultRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleResultRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cdsmrRuleTable following the RowStatus textual convention.")
_CdsmrRuleStatsTable_Object = MibTable
cdsmrRuleStatsTable = _CdsmrRuleStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 9)
)
if mibBuilder.loadTexts:
    cdsmrRuleStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleStatsTable.setDescription("A table that is used to specify attributes of an application-layer message to be matched and the resulting behavior for handling the message.")
_CdsmrRuleStatsTableEntry_Object = MibTableRow
cdsmrRuleStatsTableEntry = _CdsmrRuleStatsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 9, 1)
)
cdsmrRuleStatsTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrRuleSetName"),
    (0, "CISCO-ITP-DSMR-MIB", "cdsmrRuleNumber"),
)
if mibBuilder.loadTexts:
    cdsmrRuleStatsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleStatsTableEntry.setDescription("Entries in this table provide measurements for entries in cdsmrRuleTable.")
_CdsmrRuleStatsCheckedCounts_Type = Counter32
_CdsmrRuleStatsCheckedCounts_Object = MibTableColumn
cdsmrRuleStatsCheckedCounts = _CdsmrRuleStatsCheckedCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 9, 1, 1),
    _CdsmrRuleStatsCheckedCounts_Type()
)
cdsmrRuleStatsCheckedCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrRuleStatsCheckedCounts.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleStatsCheckedCounts.setUnits("checks")
if mibBuilder.loadTexts:
    cdsmrRuleStatsCheckedCounts.setDescription("Count of the number of times this rule was checked.")
_CdsmrRuleStatsMatchCounts_Type = Counter32
_CdsmrRuleStatsMatchCounts_Object = MibTableColumn
cdsmrRuleStatsMatchCounts = _CdsmrRuleStatsMatchCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 9, 1, 2),
    _CdsmrRuleStatsMatchCounts_Type()
)
cdsmrRuleStatsMatchCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrRuleStatsMatchCounts.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleStatsMatchCounts.setUnits("matches")
if mibBuilder.loadTexts:
    cdsmrRuleStatsMatchCounts.setDescription("Count of the number of times this rule was matched.")
_CdsmrRuleStatsRoutedCounts_Type = Counter32
_CdsmrRuleStatsRoutedCounts_Object = MibTableColumn
cdsmrRuleStatsRoutedCounts = _CdsmrRuleStatsRoutedCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 1, 9, 1, 3),
    _CdsmrRuleStatsRoutedCounts_Type()
)
cdsmrRuleStatsRoutedCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrRuleStatsRoutedCounts.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrRuleStatsRoutedCounts.setUnits("successes")
if mibBuilder.loadTexts:
    cdsmrRuleStatsRoutedCounts.setDescription("Count of the number of times this rule was matched and packet was routed using mechanism specified by result.")
_CiscoItpDsmrMIBConform_ObjectIdentity = ObjectIdentity
ciscoItpDsmrMIBConform = _CiscoItpDsmrMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 2)
)
_CiscoItpDsmrMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoItpDsmrMIBCompliances = _CiscoItpDsmrMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 2, 1)
)
_CiscoItpDsmrMIBGroups_ObjectIdentity = ObjectIdentity
ciscoItpDsmrMIBGroups = _CiscoItpDsmrMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 2, 2)
)

# Managed Objects groups

ciscoItpDsmrInstanceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 2, 2, 1)
)
ciscoItpDsmrInstanceGroup.setObjects(
      *(("CISCO-ITP-DSMR-MIB", "cdsmrTableLoadNotifEnabled"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstLastChanged"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstLastLoadTime"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstLoadStatus"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstLastURL"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstDeliveredSmppCounts"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstDeliveredUcpCounts"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstDeliveredGsmCounts"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstDeferredGsmCounts"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstGsmStatusReports"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstUcpNotifications"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstSmppDeliveryReceipts"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstRoutingFailures"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstResultFailures"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstInternalErrors"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstParseErrors"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstResourceErrors"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstProvisioningErrors"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstDestUnreachableErrors"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstDestSignalErrors"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstTimeOuts"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstBlockedPackets"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstRoutingRequestsRcvdGsm"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstRoutingRequestsRcvdIs41"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstRoutingRequestsRcvdUcp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstRoutingRequestsRcvdSmpp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpDsmrInstanceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpDsmrInstanceGroup.setDescription("A collection of objects providing information on DSMR per instance of signalling point.")

ciscoItpDsmrResultGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 2, 2, 2)
)
ciscoItpDsmrResultGroup.setObjects(
      *(("CISCO-ITP-DSMR-MIB", "cdsmrResultGroupServerType"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultGroupCdrConsolidation"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultGroupIdentifier"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultGroupQueueLimit"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultGroupQueueTimeLimit"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultGroupMatchSmppId"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultGroupMatchSmppType"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultGroupMatchUcpId"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultGroupRowStatus"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultDestinationType"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultParameters"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultDestinationName"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultPc"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultSsn"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultGt"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultTransType"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultGti"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultNp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultNai"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultWeight"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultCounts"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultNetwork"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultRowStatus"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultIpRemotePortNumber"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultIpRemoteIpAddrType"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultIpRemoteIpAddress"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultIpProfileName"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultIpWeight"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrResultIpRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpDsmrResultGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpDsmrResultGroup.setDescription("A collection of objects providing information used to configure distributed short message routing result groups and entries.")

ciscoItpDsmrAddressGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 2, 2, 3)
)
ciscoItpDsmrAddressGroup.setObjects(
      *(("CISCO-ITP-DSMR-MIB", "cdsmrAddressResultParameters"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrAddressResultNetwork"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrAddressResultType"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrAddressResultOctet"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrAddressResultTransType"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrAddressResultGti"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrAddressResultNp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrAddressResultNai"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrAddressResultPc"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrAddressResultSsn"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrAddressResultRuleNumber"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrAddressMatchCounts"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrAddressRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpDsmrAddressGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpDsmrAddressGroup.setDescription("A collection of objects providing information used to configure distributed short message routing address tables.")

ciscoItpDsmrRulesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 2, 2, 4)
)
ciscoItpDsmrRulesGroup.setObjects(
      *(("CISCO-ITP-DSMR-MIB", "cdsmrRuleSetProtocol"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleSetStartDateAndTime"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleSetEndDateAndTime"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleSetRowStatus"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOperationType"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleCdrServiceQueue"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleInputParameters"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestPort"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmeGta"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmeNai"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmeNp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmeMinDigits"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmeMaxDigits"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmeTable"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmeTableNai"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmeTableNp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmscGta"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmscNai"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmscNp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmscMinDigits"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleDestSmscMaxDigits"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigImsiGta"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigImsiNai"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigImsiNp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigImsiMinDigits"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigImsiMaxDigits"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigImsiTable"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmeGta"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmeNai"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmeNp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmeMinDigits"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmeMaxDigits"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmeTable"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmeTableNai"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmeTableNp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmscGta"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmscNai"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmscNp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmscMinDigits"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmscMaxDigits"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmscTable"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmscTableNai"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleOrigSmscTableNp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleProtocolId"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleTeleserviceId"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleResultParameters"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleResultNetwork"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleResultType"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleResultOctet"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleResultTransType"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleResultGti"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleResultNp"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleResultNai"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleResultPc"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleResultSsn"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleResultRuleNumber"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleResultRowStatus"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleStatsMatchCounts"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleStatsCheckedCounts"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrRuleStatsRoutedCounts"))
)
if mibBuilder.loadTexts:
    ciscoItpDsmrRulesGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpDsmrRulesGroup.setDescription("A collection of objects providing information used to configure rules used for distributed short message routing.")


# Notification objects

ciscoItpDsmrTableLoad = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 0, 1)
)
ciscoItpDsmrTableLoad.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstLoadStatus"),
        ("CISCO-ITP-DSMR-MIB", "cdsmrInstLastURL"))
)
if mibBuilder.loadTexts:
    ciscoItpDsmrTableLoad.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpDsmrTableLoad.setDescription("This notification is generated whenever a load operation is started or completed.")


# Notifications groups

ciscoItpDsmrNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 2, 2, 6)
)
ciscoItpDsmrNotificationsGroup.setObjects(
    ("CISCO-ITP-DSMR-MIB", "ciscoItpDsmrTableLoad")
)
if mibBuilder.loadTexts:
    ciscoItpDsmrNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpDsmrNotificationsGroup.setDescription("Distributed short message routing notification objects.")


# Agent capabilities


# Module compliance

ciscoItpDsmrMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 1300, 2, 1, 1)
)
ciscoItpDsmrMIBCompliance.setObjects(
      *(("CISCO-ITP-DSMR-MIB", "ciscoItpDsmrInstanceGroup"),
        ("CISCO-ITP-DSMR-MIB", "ciscoItpDsmrResultGroup"),
        ("CISCO-ITP-DSMR-MIB", "ciscoItpDsmrAddressGroup"),
        ("CISCO-ITP-DSMR-MIB", "ciscoItpDsmrRulesGroup"),
        ("CISCO-ITP-DSMR-MIB", "ciscoItpDsmrNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoItpDsmrMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpDsmrMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco CISCO-ITP-MLR-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-DSMR-MIB",
    **{"CdsmrMaximumDigits": CdsmrMaximumDigits,
       "CdsmrMinimumDigits": CdsmrMinimumDigits,
       "CdsmrResultDestinationType": CdsmrResultDestinationType,
       "CdsmrResultOctet": CdsmrResultOctet,
       "CdsmrResultParameters": CdsmrResultParameters,
       "CdsmrResultType": CdsmrResultType,
       "ciscoItpDsmrMIB": ciscoItpDsmrMIB,
       "ciscoItpDsmrMIBNotifs": ciscoItpDsmrMIBNotifs,
       "ciscoItpDsmrTableLoad": ciscoItpDsmrTableLoad,
       "ciscoItpDsmrMIBObjects": ciscoItpDsmrMIBObjects,
       "cdsmrScalars": cdsmrScalars,
       "cdsmrTableLoadNotifEnabled": cdsmrTableLoadNotifEnabled,
       "cdsmrInstTable": cdsmrInstTable,
       "cdsmrInstTableEntry": cdsmrInstTableEntry,
       "cdsmrInstLastChanged": cdsmrInstLastChanged,
       "cdsmrInstLastLoadTime": cdsmrInstLastLoadTime,
       "cdsmrInstLoadStatus": cdsmrInstLoadStatus,
       "cdsmrInstLastURL": cdsmrInstLastURL,
       "cdsmrInstDeliveredSmppCounts": cdsmrInstDeliveredSmppCounts,
       "cdsmrInstDeliveredUcpCounts": cdsmrInstDeliveredUcpCounts,
       "cdsmrInstDeliveredGsmCounts": cdsmrInstDeliveredGsmCounts,
       "cdsmrInstDeferredGsmCounts": cdsmrInstDeferredGsmCounts,
       "cdsmrInstGsmStatusReports": cdsmrInstGsmStatusReports,
       "cdsmrInstUcpNotifications": cdsmrInstUcpNotifications,
       "cdsmrInstSmppDeliveryReceipts": cdsmrInstSmppDeliveryReceipts,
       "cdsmrInstRoutingFailures": cdsmrInstRoutingFailures,
       "cdsmrInstResultFailures": cdsmrInstResultFailures,
       "cdsmrInstInternalErrors": cdsmrInstInternalErrors,
       "cdsmrInstParseErrors": cdsmrInstParseErrors,
       "cdsmrInstResourceErrors": cdsmrInstResourceErrors,
       "cdsmrInstProvisioningErrors": cdsmrInstProvisioningErrors,
       "cdsmrInstDestUnreachableErrors": cdsmrInstDestUnreachableErrors,
       "cdsmrInstDestSignalErrors": cdsmrInstDestSignalErrors,
       "cdsmrInstTimeOuts": cdsmrInstTimeOuts,
       "cdsmrInstBlockedPackets": cdsmrInstBlockedPackets,
       "cdsmrInstRoutingRequestsRcvdGsm": cdsmrInstRoutingRequestsRcvdGsm,
       "cdsmrInstRoutingRequestsRcvdIs41": cdsmrInstRoutingRequestsRcvdIs41,
       "cdsmrInstRoutingRequestsRcvdUcp": cdsmrInstRoutingRequestsRcvdUcp,
       "cdsmrInstRoutingRequestsRcvdSmpp": cdsmrInstRoutingRequestsRcvdSmpp,
       "cdsmrInstRowStatus": cdsmrInstRowStatus,
       "cdsmrResultGroupTable": cdsmrResultGroupTable,
       "cdsmrResultGroupTableEntry": cdsmrResultGroupTableEntry,
       "cdsmrResultGroupName": cdsmrResultGroupName,
       "cdsmrResultGroupServerType": cdsmrResultGroupServerType,
       "cdsmrResultGroupCdrConsolidation": cdsmrResultGroupCdrConsolidation,
       "cdsmrResultGroupIdentifier": cdsmrResultGroupIdentifier,
       "cdsmrResultGroupQueueLimit": cdsmrResultGroupQueueLimit,
       "cdsmrResultGroupQueueTimeLimit": cdsmrResultGroupQueueTimeLimit,
       "cdsmrResultGroupMatchSmppId": cdsmrResultGroupMatchSmppId,
       "cdsmrResultGroupMatchSmppType": cdsmrResultGroupMatchSmppType,
       "cdsmrResultGroupMatchUcpId": cdsmrResultGroupMatchUcpId,
       "cdsmrResultGroupRowStatus": cdsmrResultGroupRowStatus,
       "cdsmrResultIpTable": cdsmrResultIpTable,
       "cdsmrResultIpTableEntry": cdsmrResultIpTableEntry,
       "cdsmrResultIpNumber": cdsmrResultIpNumber,
       "cdsmrResultIpRemotePortNumber": cdsmrResultIpRemotePortNumber,
       "cdsmrResultIpRemoteIpAddrType": cdsmrResultIpRemoteIpAddrType,
       "cdsmrResultIpRemoteIpAddress": cdsmrResultIpRemoteIpAddress,
       "cdsmrResultIpProfileName": cdsmrResultIpProfileName,
       "cdsmrResultIpWeight": cdsmrResultIpWeight,
       "cdsmrResultIpRowStatus": cdsmrResultIpRowStatus,
       "cdsmrResultTable": cdsmrResultTable,
       "cdsmrResultTableEntry": cdsmrResultTableEntry,
       "cdsmrResultNumber": cdsmrResultNumber,
       "cdsmrResultDestinationType": cdsmrResultDestinationType,
       "cdsmrResultParameters": cdsmrResultParameters,
       "cdsmrResultDestinationName": cdsmrResultDestinationName,
       "cdsmrResultPc": cdsmrResultPc,
       "cdsmrResultSsn": cdsmrResultSsn,
       "cdsmrResultGt": cdsmrResultGt,
       "cdsmrResultTransType": cdsmrResultTransType,
       "cdsmrResultGti": cdsmrResultGti,
       "cdsmrResultNp": cdsmrResultNp,
       "cdsmrResultNai": cdsmrResultNai,
       "cdsmrResultWeight": cdsmrResultWeight,
       "cdsmrResultNetwork": cdsmrResultNetwork,
       "cdsmrResultCounts": cdsmrResultCounts,
       "cdsmrResultRowStatus": cdsmrResultRowStatus,
       "cdsmrAddressTable": cdsmrAddressTable,
       "cdsmrAddressTableEntry": cdsmrAddressTableEntry,
       "cdsmrAddressTableName": cdsmrAddressTableName,
       "cdsmrAddressType": cdsmrAddressType,
       "cdsmrAddressDigits": cdsmrAddressDigits,
       "cdsmrAddressExactMatch": cdsmrAddressExactMatch,
       "cdsmrAddressResultParameters": cdsmrAddressResultParameters,
       "cdsmrAddressResultNetwork": cdsmrAddressResultNetwork,
       "cdsmrAddressResultType": cdsmrAddressResultType,
       "cdsmrAddressResultOctet": cdsmrAddressResultOctet,
       "cdsmrAddressResultTransType": cdsmrAddressResultTransType,
       "cdsmrAddressResultGti": cdsmrAddressResultGti,
       "cdsmrAddressResultNp": cdsmrAddressResultNp,
       "cdsmrAddressResultNai": cdsmrAddressResultNai,
       "cdsmrAddressResultPc": cdsmrAddressResultPc,
       "cdsmrAddressResultSsn": cdsmrAddressResultSsn,
       "cdsmrAddressResultRuleNumber": cdsmrAddressResultRuleNumber,
       "cdsmrAddressMatchCounts": cdsmrAddressMatchCounts,
       "cdsmrAddressRowStatus": cdsmrAddressRowStatus,
       "cdsmrRuleSetTable": cdsmrRuleSetTable,
       "cdsmrRuleSetTableEntry": cdsmrRuleSetTableEntry,
       "cdsmrRuleSetName": cdsmrRuleSetName,
       "cdsmrRuleSetProtocol": cdsmrRuleSetProtocol,
       "cdsmrRuleSetStartDateAndTime": cdsmrRuleSetStartDateAndTime,
       "cdsmrRuleSetEndDateAndTime": cdsmrRuleSetEndDateAndTime,
       "cdsmrRuleSetRowStatus": cdsmrRuleSetRowStatus,
       "cdsmrRuleTable": cdsmrRuleTable,
       "cdsmrRuleTableEntry": cdsmrRuleTableEntry,
       "cdsmrRuleNumber": cdsmrRuleNumber,
       "cdsmrRuleOperationType": cdsmrRuleOperationType,
       "cdsmrRuleCdrServiceQueue": cdsmrRuleCdrServiceQueue,
       "cdsmrRuleInputParameters": cdsmrRuleInputParameters,
       "cdsmrRuleDestPort": cdsmrRuleDestPort,
       "cdsmrRuleDestSmeGta": cdsmrRuleDestSmeGta,
       "cdsmrRuleDestSmeNai": cdsmrRuleDestSmeNai,
       "cdsmrRuleDestSmeNp": cdsmrRuleDestSmeNp,
       "cdsmrRuleDestSmeMinDigits": cdsmrRuleDestSmeMinDigits,
       "cdsmrRuleDestSmeMaxDigits": cdsmrRuleDestSmeMaxDigits,
       "cdsmrRuleDestSmeTable": cdsmrRuleDestSmeTable,
       "cdsmrRuleDestSmeTableNai": cdsmrRuleDestSmeTableNai,
       "cdsmrRuleDestSmeTableNp": cdsmrRuleDestSmeTableNp,
       "cdsmrRuleDestSmscGta": cdsmrRuleDestSmscGta,
       "cdsmrRuleDestSmscNai": cdsmrRuleDestSmscNai,
       "cdsmrRuleDestSmscNp": cdsmrRuleDestSmscNp,
       "cdsmrRuleDestSmscMinDigits": cdsmrRuleDestSmscMinDigits,
       "cdsmrRuleDestSmscMaxDigits": cdsmrRuleDestSmscMaxDigits,
       "cdsmrRuleOrigImsiGta": cdsmrRuleOrigImsiGta,
       "cdsmrRuleOrigImsiNai": cdsmrRuleOrigImsiNai,
       "cdsmrRuleOrigImsiNp": cdsmrRuleOrigImsiNp,
       "cdsmrRuleOrigImsiMinDigits": cdsmrRuleOrigImsiMinDigits,
       "cdsmrRuleOrigImsiMaxDigits": cdsmrRuleOrigImsiMaxDigits,
       "cdsmrRuleOrigImsiTable": cdsmrRuleOrigImsiTable,
       "cdsmrRuleOrigSmeGta": cdsmrRuleOrigSmeGta,
       "cdsmrRuleOrigSmeNai": cdsmrRuleOrigSmeNai,
       "cdsmrRuleOrigSmeNp": cdsmrRuleOrigSmeNp,
       "cdsmrRuleOrigSmeMinDigits": cdsmrRuleOrigSmeMinDigits,
       "cdsmrRuleOrigSmeMaxDigits": cdsmrRuleOrigSmeMaxDigits,
       "cdsmrRuleOrigSmeTable": cdsmrRuleOrigSmeTable,
       "cdsmrRuleOrigSmeTableNai": cdsmrRuleOrigSmeTableNai,
       "cdsmrRuleOrigSmeTableNp": cdsmrRuleOrigSmeTableNp,
       "cdsmrRuleOrigSmscGta": cdsmrRuleOrigSmscGta,
       "cdsmrRuleOrigSmscNai": cdsmrRuleOrigSmscNai,
       "cdsmrRuleOrigSmscNp": cdsmrRuleOrigSmscNp,
       "cdsmrRuleOrigSmscMinDigits": cdsmrRuleOrigSmscMinDigits,
       "cdsmrRuleOrigSmscMaxDigits": cdsmrRuleOrigSmscMaxDigits,
       "cdsmrRuleOrigSmscTable": cdsmrRuleOrigSmscTable,
       "cdsmrRuleOrigSmscTableNai": cdsmrRuleOrigSmscTableNai,
       "cdsmrRuleOrigSmscTableNp": cdsmrRuleOrigSmscTableNp,
       "cdsmrRuleProtocolId": cdsmrRuleProtocolId,
       "cdsmrRuleTeleserviceId": cdsmrRuleTeleserviceId,
       "cdsmrRuleResultParameters": cdsmrRuleResultParameters,
       "cdsmrRuleResultNetwork": cdsmrRuleResultNetwork,
       "cdsmrRuleResultType": cdsmrRuleResultType,
       "cdsmrRuleResultOctet": cdsmrRuleResultOctet,
       "cdsmrRuleResultTransType": cdsmrRuleResultTransType,
       "cdsmrRuleResultGti": cdsmrRuleResultGti,
       "cdsmrRuleResultNp": cdsmrRuleResultNp,
       "cdsmrRuleResultNai": cdsmrRuleResultNai,
       "cdsmrRuleResultPc": cdsmrRuleResultPc,
       "cdsmrRuleResultSsn": cdsmrRuleResultSsn,
       "cdsmrRuleResultRuleNumber": cdsmrRuleResultRuleNumber,
       "cdsmrRuleResultRowStatus": cdsmrRuleResultRowStatus,
       "cdsmrRuleStatsTable": cdsmrRuleStatsTable,
       "cdsmrRuleStatsTableEntry": cdsmrRuleStatsTableEntry,
       "cdsmrRuleStatsCheckedCounts": cdsmrRuleStatsCheckedCounts,
       "cdsmrRuleStatsMatchCounts": cdsmrRuleStatsMatchCounts,
       "cdsmrRuleStatsRoutedCounts": cdsmrRuleStatsRoutedCounts,
       "ciscoItpDsmrMIBConform": ciscoItpDsmrMIBConform,
       "ciscoItpDsmrMIBCompliances": ciscoItpDsmrMIBCompliances,
       "ciscoItpDsmrMIBCompliance": ciscoItpDsmrMIBCompliance,
       "ciscoItpDsmrMIBGroups": ciscoItpDsmrMIBGroups,
       "ciscoItpDsmrInstanceGroup": ciscoItpDsmrInstanceGroup,
       "ciscoItpDsmrResultGroup": ciscoItpDsmrResultGroup,
       "ciscoItpDsmrAddressGroup": ciscoItpDsmrAddressGroup,
       "ciscoItpDsmrRulesGroup": ciscoItpDsmrRulesGroup,
       "ciscoItpDsmrNotificationsGroup": ciscoItpDsmrNotificationsGroup}
)
