# SNMP MIB module (CISCO-ITP-MLR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-MLR-MIB.my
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

(CItpTcGtaLongDisplay,
 CItpTcNAI,
 CItpTcNetworkName,
 CItpTcNumberingPlan,
 CItpTcPointCode,
 CItpTcPointCodeMask,
 CItpTcServiceIndicator,
 CItpTcSubSystemNumber,
 CItpTcTableLoadStatus,
 CItpTcURL) = mibBuilder.importSymbols(
    "CISCO-ITP-TC-MIB",
    "CItpTcGtaLongDisplay",
    "CItpTcNAI",
    "CItpTcNetworkName",
    "CItpTcNumberingPlan",
    "CItpTcPointCode",
    "CItpTcPointCodeMask",
    "CItpTcServiceIndicator",
    "CItpTcSubSystemNumber",
    "CItpTcTableLoadStatus",
    "CItpTcURL")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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

ciscoMlrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 396)
)
if mibBuilder.loadTexts:
    ciscoMlrMIB.setRevisions(
        ("2004-09-22 00:00",
         "2004-04-14 00:00",
         "2004-03-23 00:00")
    )
if mibBuilder.loadTexts:
    ciscoMlrMIB.setLastUpdated("200409220000Z")
if mibBuilder.loadTexts:
    ciscoMlrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMlrMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoMlrMIB.setDescription("The MIB for providing information about Multi-layer Routing(MLR). This MIB will provide information used to control and measure SS7 messages signalling units in a SS7 Network. Message Signalling Units are routed based on information found in the SCCP, TCAP, MAP, and MAP-user layers. It uses information from these layers to make customizable routing decision based on the following criteria. - message A-address (origination SME) - message B-address (destination SME) - protocol identifier - operation code - called party address - calling party address The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides function similar to SS7 signalling point. The Multi-layer SMS router will be developed in compliance to the following standards. - GSM MAP v1, v2 and v3 MO SMS formats - GSM MAP SMS user information for MO messages - IS-41 MAP Mobile Originated SMS formats for Revisions A thru D. Acronyms and Terms A-address The originating SME of the short message. ANSI-41 ANSI standard for defining cellular radio telecommunications inter-system operation. B-address The destination SME of the short message. BCH Binary Coded Hexadecimal CdPA The SCCP Called Party Address field. CgPA The SCCP Calling Party Address field. GSM ITU standard for defining the Global System for Mobile communications. GTT Global Title Translation. A function normally performed in an STP, GTT is the procedure by which the destination signalling point and subsystem number(SSN) is determined from GTA digits (i.e., the global title) present in the signalling message. IMEI International Mobile Equipment Identity IMSI International Mobile Station Identity or International Mobile Subscriber Identity A mobile station identifier typically used in GSM networks, but is also defined for use in IS-41 networks via IS-751. IS-41 ANSI standard for defining cellular radio telecommunications inter-system operation. Unless otherwise stated, this refers to the IS-41-D specification. MAP SS7 Mobile Application Part. This layer provides mobility procedures to SS7 network applications. MAP is generically used to refer to both GSM-MAP, and the IS-41-D MAP Protocol. MC Message Center. Network element responsible for relaying and store-and-forwarding of short messages in ANSI-41 networks. MDN Mobile Directory Number. A 10-digit North American Numbering Plan number assigned to mobile users in IS-41 networks. It may be different from the MIN. MIN Mobile Identification Number. The 10-digit North American Numbering Plan number assigned to mobile users in IS-41 networks. It may be different from the MDN. MLR Multi-layer Routing MO Mobile Originated. This term is used to refer to an SMS message that is being sent from an MS to the SMSC. MS Mobile Subscriber. MS mobile station MSU Message Signal Unit MT Mobile Terminated. This term is used to refer to an SMS message that is being sent from an SMSC to an MS. MTP Message Transfer Part MTP1 Layers 1 (physical) MTP2 Layer 2 (data) and MTP3 Layer 3 (network) M2PA SS7 MTP2-User Peer-to-Peer Adaptation Layer specified by the IETF SIGTRAN working group, which provides SCTP/IP based links for MTP3. M3UA SS7 MTP3 User Adaptation Layer specified by RFC 3332 for MTP3 users like ISUP. RR Round Robin. A balancing algorithm that evenly distributes traffic among available servers. SCCP Signalling Connection Control Part. As part of the SS7 signalling protocol, it provides connectionless and connection-oriented network services above MTP Level 3. SCP Service Control Point. An element of an SS7-based Intelligent Network which performs various service functions, such as number translation, call setup and tear down, etc. SCTP Stream Control Transmission Protocol. A protocol designed by the SigTran working group of the IETF to transport messages reliably over IP networks(RFC 2960). It has been specifically designed with PSTN signalling in mind, but is meant to be a general IP transport protocol. SG Signalling Gateway. SIM Subscriber Identity Module SME Short Message Entity. An entity that may send or receive short messages, and may be fixed or mobile. SM Short Message SMD-PP Short Message Delivery Point to Point. SMS Short Message Service, as defined in GSM and IS-41-D. SMS-MO Short Message Service Mobile Originated. SMS-MT Short Message Service Mobile Terminated. SMSC Short Message Service Center. Network element responsible for relaying and store-and-forwarding of short messages. SRI Send Routing Information or Send Routing Information for Short Messages. Refers to the procedure by which an SMSC requests the HLR to send current routing information for a particular mobile user. SRI-SM Send Routing Information Short Message SSP Service Switching Point. An element of an SS7-based Intelligent Network that performs call origination, termination, or tandem switching. STP Signal Transfer Point. An element of an SS7-based Intelligent Network that performs routing of the SS7 signalling. SUA SS7 SCCP User Adaptation Layer specified by IETF SIGTRAN for SCCP users, like GSM MAP, UMTS RANAP, CDMA IS-41, CDMA IS-634, IN INAP, CAMEL CAP. TCAP Transaction Capability Application Part. The application layer of the SS7 signalling protocol. WRR Weighted Round Robin. A variation of the round robin algorithm that uses server weights to allow uneven distribution of traffic among a set of available servers. Multi-layer processing consists of four basic phases as follows. Global Title Processing Trigger Processing(primary and secondary) Rule Set Processing Result group Processing Example scenario. The SMS messages sent by origin SME (typically a mobile handset) and sent to the MSC controlling the area in which the origin SME resides. The MSC then initiates a dialogue with the home SMSC specified by the origin SME to route the SMS MO message. SMS MO traffic will arrive as an SCCP packet, and the Routing Indicator(RI) may specify either 'route-on-global-title' (RI=GT) or 'route-on-subsystem' (RI=PC/SSN). The destination GT will be used to locate the global title address that applies to the destination address. Triggers are applied directly to global title addresses. Therefore, trigger processing consists of checking for the existence of primary trigger and then processing of secondary triggers. If the message matches a trigger then rule set processing can be performed to determine what will be modified in message and how the message will be routed. The messages may be sent to new destination address, application server, point-code or result group. Or it could be forwarded without any modification (CONTINUE) or it could be dropped (BLOCK). Result processing balances the delivery of messages to Point-codes or application servers based on Weighted Round Robin(WRR). ********************************************")


# Types definitions


# TEXTUAL-CONVENTIONS



class CmlrAddressDigits(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )

    if mibBuilder.loadTexts:
        description = "The configured digits of A-address or B-address specified in the format indicated by CmlrAddressType. All values are entered in binary and represent digits All values are encoded as hexidecimal values and represent the following characters by address type are as follows. CmlrAddressType: 'bch' GSM: Encoding Character 0000-1001 0-9 1010 * 1011 # 1100 a 1101 b 1110 c 1111 filler ANSI-41 0000-1001 0-9 1010 Spare 1011 Code 11 1100 Code 12 1101 * 1110 # 1111 ST (or filler) CmlrAddressType: 'gmsDa' |0 0 0 0 1 1 1 1 b7 b b b b |0 0 1 1 0 0 1 1 b6 4 3 2 1 |0 1 0 1 0 1 0 1 b5 ----------------------------------- 0 0 0 0 |@ . SP 0 P p 0 0 0 1 | _ ! 1 A Q a q 0 0 1 0 |$ F DQ 2 B R b r 0 0 1 1 | G # 3 C S c s 0 1 0 0 | . 4 D T d t 0 1 0 1 | . % 5 E U e u 0 1 1 0 | . & 6 F V f v 0 1 1 1 | . ' 7 G W g w 1 0 0 0 | S ( 8 H X h x 1 0 0 1 | T ) 9 I Y i y 1 0 1 0 |LF . * : J Z j z 1 0 1 1 | 1) + ; K k 1 1 0 0 | , < L l 1 1 0 1 |CR - = M m 1 1 1 0 | . > N n . 1 1 1 1 | / ? O o 'SP' - Space 'LF' - Line Feed 'DQ' - Double quote '.' = Special characters outside standard ASCII See 6.2.1 GSM 7 bit Default Alphabet Table. The string will consists of N Octets were the first n-1 octets represent the hexadecimal address. The last Octet specifies the number of bits used to match the calling address. For example, when CmlrAddressType is Binary Coded Hexadecimal the following entries illustrate why the trailing number of match bits is required. '081000000000000000000C' match '081' '0810000000000000000010' match '0810' "
    if mibBuilder.loadTexts:
        reference = "GSM 04.08 Table 10.5.118,ANSI T1.114.5 Figure 8 and ETSI TS 123 038 V5.0.0 (2002-03)"


class CmlrAddressType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("bch", 1),
          ("gsmDa", 2))
    )

    if mibBuilder.loadTexts:
        description = "List of possible table types. 'bch' : Binary Coded Hexadecimal 'gsmDa' : GSM 7 bit Default Alphabet"


class CmlrId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "A numeric identifier used to specify an entry in a list. Zero is a special value used to indicate no entry."


class CmlrName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )

    if mibBuilder.loadTexts:
        description = "The configured name used to identify various tables used by MLR. An octet string specified by an administrator that must be in human-readable form. The names must conform to the allowed characters that can be specified via Command Line Interface(CLI). The names cannot contain control character and should not contain leading or trailing white space."


class CmlrResultOctet(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
        ValueSizeConstraint(255, 255),
    )

    if mibBuilder.loadTexts:
        description = "An octet string that contains various types of output from a rule set. The information in this object will be formatted as follows. CmlrResultType: None : Octet string with length of zero. asname : Application Server name formatted as CItpTcXuaName. group : Result group formatted as CmlrName. gt : The global title address formatted as CItpTcGtaLongDisplay pc : Not applicable. block : Octet string with length of zero. continue: Octet string with length of zero. address : The address table name specified by the cmlrAddressTableName object. ruleset : The ruleset table name specified by the cmlrRuleSetName object. An octet string specified by an administrator that must be in human-readable form. The names must conform to the allowed characters that can be specified via Command Line Interface(CLI). The names cannot contain control character and should not contain leading or trailing white space."


class CmlrResultParameters(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("network", 0),
          ("octet", 1),
          ("tranType", 2),
          ("gti", 3),
          ("np", 4),
          ("nai", 5),
          ("pc", 6),
          ("ssn", 7))
    )
    if mibBuilder.loadTexts:
        description = "In order to specify the results of MLR statements different values in the packet can be modified. These values are determined by a combination of variant and operation type. This object indicates which objects will be used to form a result action as follows. 'network' : specifies network 'octet' : specifies octet string 'tranType' : specifies translation type 'gti' : specifies global title indicator 'np' : specifies numbering plan 'nai' : specifies nature of address 'pc' : specifies point-code 'ssn' : specifies subsystem number"


class CmlrResultType(TextualConvention, Integer32):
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
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("asname", 2),
          ("group", 3),
          ("gt", 4),
          ("pc", 5),
          ("pcSsn", 6),
          ("block", 7),
          ("continue", 8),
          ("address", 9),
          ("ruleset", 10))
    )

    if mibBuilder.loadTexts:
        description = "List of possible result types. 'none' : Result not specified. 'asname' : Message will be routed to a particular destination M3UA or SUA Application Server(AS). 'group' : Message will be routed using information specified in result group. 'gt' : Message will be routed using SCCP global title. 'pc' : Message will be routed using the specified destination point code. 'pcSsn' : Message will be routed using the specified destination point code and subsystem number. 'block' : Message will be discarded. 'continue': Message signal units will be processed by the normal SCCP routing. 'address' : Address table will be search to allow MSU to be routed or modified based on address information. 'ruleset' : Message processed by ruleset to allow MSU to be routed or modified based on information specified in MSU."


class CmlrRuleProtocol(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("gsmMap", 2),
          ("ansi41", 3))
    )

    if mibBuilder.loadTexts:
        description = "The list of possible protocol types. 'none' : Protocol not specified and will default to value based on variant or other configuration information. 'gsmMap' : Global system for mobile communications Mobile Application Part operations should be matched by this rule. 'ansi41' : Indicates that only ANSI-41 operations should be matched by this rule."


class CmlrRuleSetName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )

    if mibBuilder.loadTexts:
        description = "The configured name used to identify a set of rules within an specified network. An octet string specified by an administrator that must be in human-readable form. The names must conform to the allowed characters that can be specified via Command Line Interface(CLI). The names cannot contain control character and should not contain leading or trailing white space."


class CmlrMinimumDigits(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )

    if mibBuilder.loadTexts:
        description = "Minimum number of digits that global title address can contain and match rule. The minimum number of digits must be greater than or equal to the length of the specified address. This parameter does not apply when the global title address length is set to zero."


class CmlrMaximumDigits(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )

    if mibBuilder.loadTexts:
        description = "Maximum number of digits that global title address can contain and match rule. The maximum number of digits must be greater than or equal to the length of the specified address. Also, the maximum number of digits must be greater than or equal to minimum number of digits. This parameter does not apply when the global title address length is set to zero."


# MIB Managed Objects in the order of their OIDs

_CiscoMlrMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoMlrMIBNotifs = _CiscoMlrMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 0)
)
_CiscoMlrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoMlrMIBObjects = _CiscoMlrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1)
)
_CmlrScalars_ObjectIdentity = ObjectIdentity
cmlrScalars = _CmlrScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 0)
)


class _CmlrTableLoadNotifEnabled_Type(TruthValue):
    """Custom type cmlrTableLoadNotifEnabled based on TruthValue"""
    defaultValue = 2


_CmlrTableLoadNotifEnabled_Type.__name__ = "TruthValue"
_CmlrTableLoadNotifEnabled_Object = MibScalar
cmlrTableLoadNotifEnabled = _CmlrTableLoadNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 0, 1),
    _CmlrTableLoadNotifEnabled_Type()
)
cmlrTableLoadNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmlrTableLoadNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTableLoadNotifEnabled.setDescription("A control to enable or disable ciscoMlrTableLoad notifications as follows: 'true' Indicates that the ciscoMlrTableLoad notification should be generated when the load operations is started or completed. That is, the notification generation is enabled. 'false' Indicates that ciscoMlrTableLoad notification generation is disabled.")
_CmlrInstTable_Object = MibTable
cmlrInstTable = _CmlrInstTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1)
)
if mibBuilder.loadTexts:
    cmlrInstTable.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstTable.setDescription("A table that is used to provide information and measurements related to multi-layer routing per per signalling point.")
_CmlrInstTableEntry_Object = MibTableRow
cmlrInstTableEntry = _CmlrInstTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1)
)
cmlrInstTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
)
if mibBuilder.loadTexts:
    cmlrInstTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstTableEntry.setDescription("Each entry in this table provides information on each signalling pointer supported by this device. Each entry provides information on modification to the configuration statements related to multi-layer routing and general measurements.")
_CmlrInstLastChanged_Type = TimeStamp
_CmlrInstLastChanged_Object = MibTableColumn
cmlrInstLastChanged = _CmlrInstLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 1),
    _CmlrInstLastChanged_Type()
)
cmlrInstLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstLastChanged.setDescription("The value of sysUpTime at the time of the last creation or deletion of an entry in the Multi-Layer routing table defined for this signalling point. If the local network management subsystem is re-initialized, then this object contains the sysUpTime at the time when this occurred. This value can be used to prevent unnecessary walks of the various take supporting multi-layer routing.")
_CmlrInstLastLoadTime_Type = TimeStamp
_CmlrInstLastLoadTime_Object = MibTableColumn
cmlrInstLastLoadTime = _CmlrInstLastLoadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 2),
    _CmlrInstLastLoadTime_Type()
)
cmlrInstLastLoadTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstLastLoadTime.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstLastLoadTime.setDescription("The value of sysUpTime at the time of the last load of the Multi-Layer Routing table using file format for this signalling point.")
_CmlrInstLoadStatus_Type = CItpTcTableLoadStatus
_CmlrInstLoadStatus_Object = MibTableColumn
cmlrInstLoadStatus = _CmlrInstLoadStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 3),
    _CmlrInstLoadStatus_Type()
)
cmlrInstLoadStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstLoadStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstLoadStatus.setDescription("The status of the current load or status from the prior load operation. This object will have a value of loadInProgress while the load operation is in progress. The cmlrInstLastLoadTime contains a timestamp indicating when the load operation is completed.")
_CmlrInstLastURL_Type = CItpTcURL
_CmlrInstLastURL_Object = MibTableColumn
cmlrInstLastURL = _CmlrInstLastURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 4),
    _CmlrInstLastURL_Type()
)
cmlrInstLastURL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstLastURL.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstLastURL.setDescription("The last URL used to load MLR table.")
_CmlrInstRoutedCounts_Type = Counter32
_CmlrInstRoutedCounts_Object = MibTableColumn
cmlrInstRoutedCounts = _CmlrInstRoutedCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 5),
    _CmlrInstRoutedCounts_Type()
)
cmlrInstRoutedCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstRoutedCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstRoutedCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstRoutedCounts.setDescription("Count of the number of times a packet was routed by MLR. This value is incremented when packet is routed with result type of 'asname', 'gt', 'pc' or 'pcSsn'.")
_CmlrInstAbortCounts_Type = Counter32
_CmlrInstAbortCounts_Object = MibTableColumn
cmlrInstAbortCounts = _CmlrInstAbortCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 6),
    _CmlrInstAbortCounts_Type()
)
cmlrInstAbortCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstAbortCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstAbortCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstAbortCounts.setDescription("Count of message signal units that could not be processed because of invalid data or were explicitly blocked as a result of MLR processing. The message signalling units will be discarded.")
_CmlrInstContinueCounts_Type = Counter32
_CmlrInstContinueCounts_Object = MibTableColumn
cmlrInstContinueCounts = _CmlrInstContinueCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 7),
    _CmlrInstContinueCounts_Type()
)
cmlrInstContinueCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstContinueCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstContinueCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstContinueCounts.setDescription("Count of message signal units that were passed back to normal SCCP processing.")
_CmlrInstSmsMoCounts_Type = Counter32
_CmlrInstSmsMoCounts_Object = MibTableColumn
cmlrInstSmsMoCounts = _CmlrInstSmsMoCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 8),
    _CmlrInstSmsMoCounts_Type()
)
cmlrInstSmsMoCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstSmsMoCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstSmsMoCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstSmsMoCounts.setDescription("Count of message signal units with operation type GSM-MAP SMS-MO.")
_CmlrInstSmsMtCounts_Type = Counter32
_CmlrInstSmsMtCounts_Object = MibTableColumn
cmlrInstSmsMtCounts = _CmlrInstSmsMtCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 9),
    _CmlrInstSmsMtCounts_Type()
)
cmlrInstSmsMtCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstSmsMtCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstSmsMtCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstSmsMtCounts.setDescription("Count of message signal units with operation type GSM-MAP SMS-MT.")
_CmlrInstSriSmCounts_Type = Counter32
_CmlrInstSriSmCounts_Object = MibTableColumn
cmlrInstSriSmCounts = _CmlrInstSriSmCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 10),
    _CmlrInstSriSmCounts_Type()
)
cmlrInstSriSmCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstSriSmCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstSriSmCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstSriSmCounts.setDescription("Count of message signal units with operation type GSM-MAP SRI-SM.")
_CmlrInstSmdPpCounts_Type = Counter32
_CmlrInstSmdPpCounts_Object = MibTableColumn
cmlrInstSmdPpCounts = _CmlrInstSmdPpCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 11),
    _CmlrInstSmdPpCounts_Type()
)
cmlrInstSmdPpCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstSmdPpCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstSmdPpCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstSmdPpCounts.setDescription("Count of message signal units with operation type ANSI-41 SMD-PP.")
_CmlrInstAlertScCounts_Type = Counter32
_CmlrInstAlertScCounts_Object = MibTableColumn
cmlrInstAlertScCounts = _CmlrInstAlertScCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 12),
    _CmlrInstAlertScCounts_Type()
)
cmlrInstAlertScCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstAlertScCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstAlertScCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstAlertScCounts.setDescription("Count of message signal units with operation type GSM-MAP AlertSC.")
_CmlrInstSmsRequestCounts_Type = Counter32
_CmlrInstSmsRequestCounts_Object = MibTableColumn
cmlrInstSmsRequestCounts = _CmlrInstSmsRequestCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 13),
    _CmlrInstSmsRequestCounts_Type()
)
cmlrInstSmsRequestCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstSmsRequestCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstSmsRequestCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstSmsRequestCounts.setDescription("Count of message signal units with operation type ANSI-41 SMSRequest.")
_CmlrInstSmsNotifCounts_Type = Counter32
_CmlrInstSmsNotifCounts_Object = MibTableColumn
cmlrInstSmsNotifCounts = _CmlrInstSmsNotifCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 14),
    _CmlrInstSmsNotifCounts_Type()
)
cmlrInstSmsNotifCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstSmsNotifCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstSmsNotifCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstSmsNotifCounts.setDescription("Count of message signal units with operation type ANSI-41 SMSNotification.")
_CmlrInstUnsupSCCPmsgTypeCounts_Type = Counter32
_CmlrInstUnsupSCCPmsgTypeCounts_Object = MibTableColumn
cmlrInstUnsupSCCPmsgTypeCounts = _CmlrInstUnsupSCCPmsgTypeCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 15),
    _CmlrInstUnsupSCCPmsgTypeCounts_Type()
)
cmlrInstUnsupSCCPmsgTypeCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstUnsupSCCPmsgTypeCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstUnsupSCCPmsgTypeCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstUnsupSCCPmsgTypeCounts.setDescription("Count of message signal units received with unsupported SCCP message type. This object counts are also included in the cmlrInstContinueCounts object.")
_CmlrInstUnsupSegSCCPmsgCounts_Type = Counter32
_CmlrInstUnsupSegSCCPmsgCounts_Object = MibTableColumn
cmlrInstUnsupSegSCCPmsgCounts = _CmlrInstUnsupSegSCCPmsgCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 16),
    _CmlrInstUnsupSegSCCPmsgCounts_Type()
)
cmlrInstUnsupSegSCCPmsgCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstUnsupSegSCCPmsgCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstUnsupSegSCCPmsgCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstUnsupSegSCCPmsgCounts.setDescription("Count of message signal units received with unsupported segmented SCCP message. This object counts are also included in the cmlrInstContinueCounts object.")
_CmlrInstUnsupportedMsgCounts_Type = Counter32
_CmlrInstUnsupportedMsgCounts_Object = MibTableColumn
cmlrInstUnsupportedMsgCounts = _CmlrInstUnsupportedMsgCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 17),
    _CmlrInstUnsupportedMsgCounts_Type()
)
cmlrInstUnsupportedMsgCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstUnsupportedMsgCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstUnsupportedMsgCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstUnsupportedMsgCounts.setDescription("Count of message signal units received that could not be processed because the messages contained an unsupported command type or contents of messages was unsupported. This object counts are also included in the cmlrInstContinueCounts object.")
_CmlrInstParsingErrorCounts_Type = Counter32
_CmlrInstParsingErrorCounts_Object = MibTableColumn
cmlrInstParsingErrorCounts = _CmlrInstParsingErrorCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 18),
    _CmlrInstParsingErrorCounts_Type()
)
cmlrInstParsingErrorCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstParsingErrorCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstParsingErrorCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstParsingErrorCounts.setDescription("Count of message signal units received that could not be processed because of a parsing error. This object counts are also included in the cmlrInstContinueCounts object.")
_CmlrInstNoResultCounts_Type = Counter32
_CmlrInstNoResultCounts_Object = MibTableColumn
cmlrInstNoResultCounts = _CmlrInstNoResultCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 19),
    _CmlrInstNoResultCounts_Type()
)
cmlrInstNoResultCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstNoResultCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstNoResultCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstNoResultCounts.setDescription("Count of message signal units received that matched a trigger or rule that did not specify a result. This object counts are also included in the cmlrInstContinueCounts object.")
_CmlrInstResultContinueCounts_Type = Counter32
_CmlrInstResultContinueCounts_Object = MibTableColumn
cmlrInstResultContinueCounts = _CmlrInstResultContinueCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 20),
    _CmlrInstResultContinueCounts_Type()
)
cmlrInstResultContinueCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstResultContinueCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstResultContinueCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstResultContinueCounts.setDescription("Count of message signal units received that matched a trigger or rule that specified continue for the result. This object counts are also included in the cmlrInstContinueCounts object.")
_CmlrInstNoServerDiscardCounts_Type = Counter32
_CmlrInstNoServerDiscardCounts_Object = MibTableColumn
cmlrInstNoServerDiscardCounts = _CmlrInstNoServerDiscardCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 21),
    _CmlrInstNoServerDiscardCounts_Type()
)
cmlrInstNoServerDiscardCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstNoServerDiscardCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstNoServerDiscardCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstNoServerDiscardCounts.setDescription("Count of message signal units received that matched a trigger or rule that specified a result or result group directing MSU to application server. However, the application server was unavailable. This object counts are also included in the cmlrInstAbortCounts object.")
_CmlrInstResultGttCounts_Type = Counter32
_CmlrInstResultGttCounts_Object = MibTableColumn
cmlrInstResultGttCounts = _CmlrInstResultGttCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 22),
    _CmlrInstResultGttCounts_Type()
)
cmlrInstResultGttCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstResultGttCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstResultGttCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstResultGttCounts.setDescription("Count of message signal units received that matched a trigger or rule that specified GTT for the result. This object counts are also included in the cmlrInstContinueCounts object. ")
_CmlrInstUnparsedCounts_Type = Counter32
_CmlrInstUnparsedCounts_Object = MibTableColumn
cmlrInstUnparsedCounts = _CmlrInstUnparsedCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 23),
    _CmlrInstUnparsedCounts_Type()
)
cmlrInstUnparsedCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstUnparsedCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstUnparsedCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstUnparsedCounts.setDescription("Count of message signal units received that could not be parsed due to some type of resource shortage. This object counts are also included in the cmlrInstAbortCounts object.")
_CmlrInstResultBlockCounts_Type = Counter32
_CmlrInstResultBlockCounts_Object = MibTableColumn
cmlrInstResultBlockCounts = _CmlrInstResultBlockCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 24),
    _CmlrInstResultBlockCounts_Type()
)
cmlrInstResultBlockCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstResultBlockCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstResultBlockCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstResultBlockCounts.setDescription("Count of message signal units received that matched a trigger or rule that specified a result of block. This object counts are also included in the cmlrInstAbortCounts object.")
_CmlrInstGTImismatchCounts_Type = Counter32
_CmlrInstGTImismatchCounts_Object = MibTableColumn
cmlrInstGTImismatchCounts = _CmlrInstGTImismatchCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 25),
    _CmlrInstGTImismatchCounts_Type()
)
cmlrInstGTImismatchCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstGTImismatchCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstGTImismatchCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstGTImismatchCounts.setDescription("Count of message signal units received that could not be routed because of mis-match between GTI values. This object counts are also included in the cmlrInstAbortCounts object.")
_CmlrInstAddrConvFailureCounts_Type = Counter32
_CmlrInstAddrConvFailureCounts_Object = MibTableColumn
cmlrInstAddrConvFailureCounts = _CmlrInstAddrConvFailureCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 26),
    _CmlrInstAddrConvFailureCounts_Type()
)
cmlrInstAddrConvFailureCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstAddrConvFailureCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstAddrConvFailureCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstAddrConvFailureCounts.setDescription("Count of message signal units received that could not be routed because GTT address failed to convert. This object counts are also included in the cmlrInstAbortCounts object.")
_CmlrInstDestUnavailableCounts_Type = Counter32
_CmlrInstDestUnavailableCounts_Object = MibTableColumn
cmlrInstDestUnavailableCounts = _CmlrInstDestUnavailableCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 27),
    _CmlrInstDestUnavailableCounts_Type()
)
cmlrInstDestUnavailableCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstDestUnavailableCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstDestUnavailableCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstDestUnavailableCounts.setDescription("Count of message signal units received that specified a result PC or PC and SSN and the destination point-code was unavailable. This object counts are also included in the cmlrInstAbortCounts object.")
_CmlrInstFailedTrigMatchCounts_Type = Counter32
_CmlrInstFailedTrigMatchCounts_Object = MibTableColumn
cmlrInstFailedTrigMatchCounts = _CmlrInstFailedTrigMatchCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 28),
    _CmlrInstFailedTrigMatchCounts_Type()
)
cmlrInstFailedTrigMatchCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstFailedTrigMatchCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstFailedTrigMatchCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstFailedTrigMatchCounts.setDescription("Count of message signal units received that was processed and failed to mathc any trigger. This can occur when a primary trigger specifies secondary triggers and they fail to match. This object counts are also included in the cmlrInstContinueCounts object.")
_CmlrInstDiscontinuityTime_Type = TimeStamp
_CmlrInstDiscontinuityTime_Object = MibTableColumn
cmlrInstDiscontinuityTime = _CmlrInstDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 29),
    _CmlrInstDiscontinuityTime_Type()
)
cmlrInstDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which the configuration was modified in such a way to force a discontinuity. All counters under this instance in the following tables will be reset when configuration is replaced. - cmlrTriggerTable - cmlrSubTriggerTable - cmlrAddressTable - cmlrRuleTable If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_CmlrInstNoServerContinueCounts_Type = Counter32
_CmlrInstNoServerContinueCounts_Object = MibTableColumn
cmlrInstNoServerContinueCounts = _CmlrInstNoServerContinueCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 30),
    _CmlrInstNoServerContinueCounts_Type()
)
cmlrInstNoServerContinueCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstNoServerContinueCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstNoServerContinueCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstNoServerContinueCounts.setDescription("Count of message signal units received that matched a trigger or rule that specified a result or result group directing MSU to application server. However, the application server was unavailable. This object counts are also included in the cmlrInstContinueCounts object.")
_CmlrInstResultAsCounts_Type = Counter32
_CmlrInstResultAsCounts_Object = MibTableColumn
cmlrInstResultAsCounts = _CmlrInstResultAsCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 31),
    _CmlrInstResultAsCounts_Type()
)
cmlrInstResultAsCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstResultAsCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstResultAsCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstResultAsCounts.setDescription("Count of message signal units received that matched a trigger or rule that specified result type of Application server. This object counts are also included in the cmlrInstRoutedCounts object.")
_CmlrInstResultPcCounts_Type = Counter32
_CmlrInstResultPcCounts_Object = MibTableColumn
cmlrInstResultPcCounts = _CmlrInstResultPcCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 32),
    _CmlrInstResultPcCounts_Type()
)
cmlrInstResultPcCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstResultPcCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstResultPcCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstResultPcCounts.setDescription("Count of message signal units received that matched a trigger or rule that specified result type Pointcode. This object counts are also included in the cmlrInstRoutedCounts object.")
_CmlrInstResultPcSsnCounts_Type = Counter32
_CmlrInstResultPcSsnCounts_Object = MibTableColumn
cmlrInstResultPcSsnCounts = _CmlrInstResultPcSsnCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 1, 1, 33),
    _CmlrInstResultPcSsnCounts_Type()
)
cmlrInstResultPcSsnCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrInstResultPcSsnCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrInstResultPcSsnCounts.setUnits("packets")
if mibBuilder.loadTexts:
    cmlrInstResultPcSsnCounts.setDescription("Count of message signal units received that matched a trigger or rule that specified pointcode and subsystem number. This object counts are also included in the cmlrInstRoutedCounts object.")
_CmlrTriggerTable_Object = MibTable
cmlrTriggerTable = _CmlrTriggerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2)
)
if mibBuilder.loadTexts:
    cmlrTriggerTable.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerTable.setDescription("A table that is used to configure specific routing keys to act as trigger for multi-layer routing. Entries are added to this table via cmlrTriggerRowStatus in accordance with the RowStatus convention.")
_CmlrTriggerTableEntry_Object = MibTableRow
cmlrTriggerTableEntry = _CmlrTriggerTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1)
)
cmlrTriggerTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrTableName"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrTriggerNumber"),
)
if mibBuilder.loadTexts:
    cmlrTriggerTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerTableEntry.setDescription("Each entry define a trigger to be used to perform non-standard routing of message signalling units. Each trigger entry contains information used to select traffic for further processing. Therefore, the information used to activate trigger must be unique. In addition, information referenced in the routing keys must be defined using objects from CISCO-ITP-GSCCP-MIB or CISCO-ITP-GRT-MIB management information bases.")
_CmlrTableName_Type = CmlrName
_CmlrTableName_Object = MibTableColumn
cmlrTableName = _CmlrTableName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 1),
    _CmlrTableName_Type()
)
cmlrTableName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmlrTableName.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTableName.setDescription("A name used to define a collection of multi-layer routing statements.")
_CmlrTriggerNumber_Type = CmlrId
_CmlrTriggerNumber_Object = MibTableColumn
cmlrTriggerNumber = _CmlrTriggerNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 2),
    _CmlrTriggerNumber_Type()
)
cmlrTriggerNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmlrTriggerNumber.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerNumber.setDescription("This object specifies the index for a list of triggers specified per routing table. ")


class _CmlrTriggerParameters_Type(Bits):
    """Custom type cmlrTriggerParameters based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("block", 0),
          ("continue", 1),
          ("matchAll", 2),
          ("cdpa", 3),
          ("cgpa", 4),
          ("pc", 5),
          ("gt", 6),
          ("tt", 7),
          ("gti", 8),
          ("np", 9),
          ("nai", 10),
          ("ssn", 11),
          ("pid", 12),
          ("network", 13),
          ("ruleset", 14),
          ("dpc", 15),
          ("opc", 16),
          ("opcMask", 17),
          ("si", 18))
    )

_CmlrTriggerParameters_Type.__name__ = "Bits"
_CmlrTriggerParameters_Object = MibTableColumn
cmlrTriggerParameters = _CmlrTriggerParameters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 3),
    _CmlrTriggerParameters_Type()
)
cmlrTriggerParameters.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerParameters.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerParameters.setDescription("The following options define the source and processing of triggers. 'block' : Indicates that message signal units will be dropped when they match the specified trigger. When sub-trigger(secondary triggers) exist the option will be ignored. 'continue' : Indicates that message signal units will be processed by the normal SCCP routing. The continue, block and ruleset are mutually exclusive. 'matchAll': Indicates the trigger will match all message signal unit. 'cdpa' : Indicates that the trigger is found within the SCCP called party address field(cdpa). 'cgpa' : Indicates that the trigger is found within the SCCP calling party address field(cgpa). 'pc' : Indicates that the trigger will be matched if it contains the specified point-code. The point-code within the SCCP Cdpa or CgPa will be inspected first. If the point code is not present, then the DPC in the routing label is used if CdPA, and the OPC is used for CgPA. 'gt' : Indicates that the Cgpa or CdPA trigger is to be applied to packet when routing indicator specifies global title translation(RI=GT). 'tt' : Indicates that the translation type has been specified in the cmlrTriggerTransType object. 'gti' : Indicates that the global title indicator has been specified in the cmlrTriggerGti object. 'np' : Indicates that the numbering plan has been specified in the cmlrTriggerNp object. 'nai : Indicates that the nature of specified address has been specified in the cmlrTriggerNai object. 'ssn' : Indicates that the subsystem number has been in the cmlrTriggerSsn object. 'network' : Indicates the network name has been specified in the cmlrTriggerNetwork object. 'ruleset' : Indicates the set of rules to be processed as specified in the cmlrTriggerRuleset object. 'dpc' : Indicates that the destination point-code is one of MTP3 trigger parameters. The DPC is specified in the cmlrTriggerDpc object. 'opc' : Indicates that the origination point-code is one of MTP3 trigger parameters. The OPC is specified in the cmlrTriggerOpc object. 'opcMask': Indicates that the origination point-code is qualified with a mask. one of MTP3 trigger parameters. The OPC is specified in the cmlrTriggerOpc object. 'si': Indicates that the service indicator has been specified in the cmlrTriggerSi object")


class _CmlrTriggerGt_Type(CItpTcGtaLongDisplay):
    """Custom type cmlrTriggerGt based on CItpTcGtaLongDisplay"""
    defaultHexValue = ""


_CmlrTriggerGt_Type.__name__ = "CItpTcGtaLongDisplay"
_CmlrTriggerGt_Object = MibTableColumn
cmlrTriggerGt = _CmlrTriggerGt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 4),
    _CmlrTriggerGt_Type()
)
cmlrTriggerGt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerGt.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerGt.setDescription("The global title address to be matched when either the 'cdpa' or 'cgpa' bits are set in the cmlrTriggerParameters object. This object will return a string of zero length when the cmlrTriggerParameters 'pc' bit is set.")


class _CmlrTriggerTransType_Type(CgsccpGttTransType):
    """Custom type cmlrTriggerTransType based on CgsccpGttTransType"""
    defaultValue = 0


_CmlrTriggerTransType_Type.__name__ = "CgsccpGttTransType"
_CmlrTriggerTransType_Object = MibTableColumn
cmlrTriggerTransType = _CmlrTriggerTransType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 5),
    _CmlrTriggerTransType_Type()
)
cmlrTriggerTransType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerTransType.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerTransType.setDescription("The translation type specified within the address in the message signal unit. This object will default to value based on variant unless the 'tt' bit is set in cmlrTriggerParameters object.")


class _CmlrTriggerGti_Type(CgsccpGttGlobalTitleInd):
    """Custom type cmlrTriggerGti based on CgsccpGttGlobalTitleInd"""
    defaultValue = 0


_CmlrTriggerGti_Type.__name__ = "CgsccpGttGlobalTitleInd"
_CmlrTriggerGti_Object = MibTableColumn
cmlrTriggerGti = _CmlrTriggerGti_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 6),
    _CmlrTriggerGti_Type()
)
cmlrTriggerGti.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerGti.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerGti.setDescription("The global title indicator value for the global tile address specified within the message signal unit. This object will default to value based on variant unless the 'gti' bit is set in cmlrTriggerParameters object.")


class _CmlrTriggerNp_Type(CItpTcNumberingPlan):
    """Custom type cmlrTriggerNp based on CItpTcNumberingPlan"""
    defaultValue = 0


_CmlrTriggerNp_Type.__name__ = "CItpTcNumberingPlan"
_CmlrTriggerNp_Object = MibTableColumn
cmlrTriggerNp = _CmlrTriggerNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 7),
    _CmlrTriggerNp_Type()
)
cmlrTriggerNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerNp.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerNp.setDescription("The numbering plan of the specified global title address. This object will default to value based on variant unless the 'np' bit is set in cmlrTriggerParameters object.")


class _CmlrTriggerNai_Type(CItpTcNAI):
    """Custom type cmlrTriggerNai based on CItpTcNAI"""
    defaultValue = 0


_CmlrTriggerNai_Type.__name__ = "CItpTcNAI"
_CmlrTriggerNai_Object = MibTableColumn
cmlrTriggerNai = _CmlrTriggerNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 8),
    _CmlrTriggerNai_Type()
)
cmlrTriggerNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerNai.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerNai.setDescription("Nature of Address Indicator (NAI) for GTT Selector. This object will default to value based on variant unless the 'nai' bit is set in cmlrTriggerParameters object.")


class _CmlrTriggerPc_Type(CItpTcPointCode):
    """Custom type cmlrTriggerPc based on CItpTcPointCode"""
    defaultValue = 0


_CmlrTriggerPc_Type.__name__ = "CItpTcPointCode"
_CmlrTriggerPc_Object = MibTableColumn
cmlrTriggerPc = _CmlrTriggerPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 9),
    _CmlrTriggerPc_Type()
)
cmlrTriggerPc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerPc.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerPc.setDescription("The point-code in variant-specific format. This object only has meaning when the 'pc' bit is set in the cmlrTriggerParameters object.")


class _CmlrTriggerSsn_Type(CItpTcSubSystemNumber):
    """Custom type cmlrTriggerSsn based on CItpTcSubSystemNumber"""
    defaultValue = 0


_CmlrTriggerSsn_Type.__name__ = "CItpTcSubSystemNumber"
_CmlrTriggerSsn_Object = MibTableColumn
cmlrTriggerSsn = _CmlrTriggerSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 10),
    _CmlrTriggerSsn_Type()
)
cmlrTriggerSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerSsn.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerSsn.setDescription("The subsystem number to be matched when the when the 'pc' bit is set in the cmlrTriggerParameters object.")


class _CmlrTriggerDpc_Type(CItpTcPointCode):
    """Custom type cmlrTriggerDpc based on CItpTcPointCode"""
    defaultValue = 0


_CmlrTriggerDpc_Type.__name__ = "CItpTcPointCode"
_CmlrTriggerDpc_Object = MibTableColumn
cmlrTriggerDpc = _CmlrTriggerDpc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 11),
    _CmlrTriggerDpc_Type()
)
cmlrTriggerDpc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerDpc.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerDpc.setDescription("The destination MTP3 point-code to be matched when the when the 'dpc' bit is set in the cmlrTriggerParameters object.")


class _CmlrTriggerOpc_Type(CItpTcPointCode):
    """Custom type cmlrTriggerOpc based on CItpTcPointCode"""
    defaultValue = 0


_CmlrTriggerOpc_Type.__name__ = "CItpTcPointCode"
_CmlrTriggerOpc_Object = MibTableColumn
cmlrTriggerOpc = _CmlrTriggerOpc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 12),
    _CmlrTriggerOpc_Type()
)
cmlrTriggerOpc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerOpc.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerOpc.setDescription("The origination MTP3 point-code to be matched when the when the 'opc' bit is set in the cmlrTriggerParameters object.")


class _CmlrTriggerOpcMask_Type(CItpTcPointCodeMask):
    """Custom type cmlrTriggerOpcMask based on CItpTcPointCodeMask"""
    defaultValue = 0


_CmlrTriggerOpcMask_Type.__name__ = "CItpTcPointCodeMask"
_CmlrTriggerOpcMask_Object = MibTableColumn
cmlrTriggerOpcMask = _CmlrTriggerOpcMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 13),
    _CmlrTriggerOpcMask_Type()
)
cmlrTriggerOpcMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerOpcMask.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerOpcMask.setDescription("The origination MTP3 point-code mask to be applied in combination with cmlrTriggerOpc object. The mask will be applied when 'opcMask' bit is set in the cmlrTriggerParameters object.")


class _CmlrTriggerSi_Type(CItpTcServiceIndicator):
    """Custom type cmlrTriggerSi based on CItpTcServiceIndicator"""
    defaultValue = 0


_CmlrTriggerSi_Type.__name__ = "CItpTcServiceIndicator"
_CmlrTriggerSi_Object = MibTableColumn
cmlrTriggerSi = _CmlrTriggerSi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 14),
    _CmlrTriggerSi_Type()
)
cmlrTriggerSi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerSi.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerSi.setDescription("The Service Indicator to be matched when the when the 'si' bit is set in the cmlrTriggerParameters object.")


class _CmlrTriggerNetwork_Type(CItpTcNetworkName):
    """Custom type cmlrTriggerNetwork based on CItpTcNetworkName"""
    defaultHexValue = ""


_CmlrTriggerNetwork_Type.__name__ = "CItpTcNetworkName"
_CmlrTriggerNetwork_Object = MibTableColumn
cmlrTriggerNetwork = _CmlrTriggerNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 15),
    _CmlrTriggerNetwork_Type()
)
cmlrTriggerNetwork.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerNetwork.setDescription("The network name is used to indicate the network in which the ruleset will be invoked. This object only has meaning when the 'network' bit is set in the cmlrTriggerParameters object.")


class _CmlrTriggerRuleset_Type(CmlrRuleSetName):
    """Custom type cmlrTriggerRuleset based on CmlrRuleSetName"""
    defaultHexValue = ""


_CmlrTriggerRuleset_Type.__name__ = "CmlrRuleSetName"
_CmlrTriggerRuleset_Object = MibTableColumn
cmlrTriggerRuleset = _CmlrTriggerRuleset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 16),
    _CmlrTriggerRuleset_Type()
)
cmlrTriggerRuleset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerRuleset.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerRuleset.setDescription("Specifies the ruleset table that should be used if the trigger is matched and not overruled by a secondary trigger ruleset. This object only has meaning when the 'ruleset' bit is set in the cmlrTriggerParameters object.")
_CmlrTriggerActive_Type = TruthValue
_CmlrTriggerActive_Object = MibTableColumn
cmlrTriggerActive = _CmlrTriggerActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 17),
    _CmlrTriggerActive_Type()
)
cmlrTriggerActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrTriggerActive.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerActive.setDescription("This object indicates whether this trigger is active. The trigger will be active when the corresponding GTA entry exists and has been linked to trigger. 'true' - Trigger is active and will be processed. 'false' - Trigger is inactive and will not be processed.")


class _CmlrTriggerStartDateAndTime_Type(DateAndTime):
    """Custom type cmlrTriggerStartDateAndTime based on DateAndTime"""
    defaultHexValue = "0000000000000000"


_CmlrTriggerStartDateAndTime_Type.__name__ = "DateAndTime"
_CmlrTriggerStartDateAndTime_Object = MibTableColumn
cmlrTriggerStartDateAndTime = _CmlrTriggerStartDateAndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 18),
    _CmlrTriggerStartDateAndTime_Type()
)
cmlrTriggerStartDateAndTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerStartDateAndTime.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerStartDateAndTime.setDescription("The local date and time when this trigger and sub-triggers will become active. When all bytes of octet string are set to zero then cmlrInstStartDateAndTime does not apply.")


class _CmlrTriggerEndDateAndTime_Type(DateAndTime):
    """Custom type cmlrTriggerEndDateAndTime based on DateAndTime"""
    defaultHexValue = "0000000000000000"


_CmlrTriggerEndDateAndTime_Type.__name__ = "DateAndTime"
_CmlrTriggerEndDateAndTime_Object = MibTableColumn
cmlrTriggerEndDateAndTime = _CmlrTriggerEndDateAndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 19),
    _CmlrTriggerEndDateAndTime_Type()
)
cmlrTriggerEndDateAndTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerEndDateAndTime.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerEndDateAndTime.setDescription("The local date and time this trigger and sub-triggers will become inactive. When all bytes of octet string are set to zero then cmlrInstEndDateAndTime does not apply.")
_CmlTriggerPreliminaryMatchCounts_Type = Counter32
_CmlTriggerPreliminaryMatchCounts_Object = MibTableColumn
cmlTriggerPreliminaryMatchCounts = _CmlTriggerPreliminaryMatchCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 20),
    _CmlTriggerPreliminaryMatchCounts_Type()
)
cmlTriggerPreliminaryMatchCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlTriggerPreliminaryMatchCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlTriggerPreliminaryMatchCounts.setDescription("This counter indicates that a packet has matched the contents of the primary trigger. This counter indicates which triggers are causing packets to be processed by multi-layer routing. Whether the trigger is fully matched will be indicated by the cmlrTriggerMatchCounts object. It is important to note that in the case where secondary triggers do not exist the cmlTriggerPreliminaryMatchCounts and cmlrTriggerMatchCounts will be the same.")
_CmlrTriggerMatchCounts_Type = Counter32
_CmlrTriggerMatchCounts_Object = MibTableColumn
cmlrTriggerMatchCounts = _CmlrTriggerMatchCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 21),
    _CmlrTriggerMatchCounts_Type()
)
cmlrTriggerMatchCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrTriggerMatchCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerMatchCounts.setDescription("This counter indicates that a packet has matched the trigger and the result action was performed. When a primary trigger has secondary triggers this counter indicates that the primary matched and at least one of the secondary triggers matched.")
_CmlrTriggerRowStatus_Type = RowStatus
_CmlrTriggerRowStatus_Object = MibTableColumn
cmlrTriggerRowStatus = _CmlrTriggerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 2, 1, 22),
    _CmlrTriggerRowStatus_Type()
)
cmlrTriggerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrTriggerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmlrTriggerRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cmlrTriggerTable following the RowStatus textual convention.")
_CmlrSubTriggerTable_Object = MibTable
cmlrSubTriggerTable = _CmlrSubTriggerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3)
)
if mibBuilder.loadTexts:
    cmlrSubTriggerTable.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerTable.setDescription("A table that is used to define additional triggers that work in combination with values specified in specific cmlrTriggerTable. Entries are added to this table via cmlrSubTriggerRowStatus in accordance with the RowStatus convention.")
_CmlrSubTriggerTableEntry_Object = MibTableRow
cmlrSubTriggerTableEntry = _CmlrSubTriggerTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1)
)
cmlrSubTriggerTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrTableName"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrTriggerNumber"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrSubTriggerNumber"),
)
if mibBuilder.loadTexts:
    cmlrSubTriggerTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerTableEntry.setDescription("Each entry in the cmlrSubTriggerTable works in conjunction with a entry in cmlrTriggerTable. The trigger address specified in cmlrSubTriggerTable is a secondary address and both the primary address in the cmlrTriggerTable and the secondary address must match for the packet to be routed using the specified ruleset. If the corresponding entry in the cmlrTriggerTableEntry is deleted all entries under the scope for the primary trigger will be deleted from this table. It is important to note that when cmlrTriggerBlock is set to 'true' sub-triggers cannot be created under the specified trigger(cmlrTriggerNumber).")
_CmlrSubTriggerNumber_Type = CmlrId
_CmlrSubTriggerNumber_Object = MibTableColumn
cmlrSubTriggerNumber = _CmlrSubTriggerNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 1),
    _CmlrSubTriggerNumber_Type()
)
cmlrSubTriggerNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmlrSubTriggerNumber.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerNumber.setDescription("This object specifies the index for a list of secondary triggers specified per primary trigger.")


class _CmlrSubTriggerParameters_Type(Bits):
    """Custom type cmlrSubTriggerParameters based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("block", 0),
          ("continue", 1),
          ("matchAll", 2),
          ("cdpa", 3),
          ("cgpa", 4),
          ("pc", 5),
          ("gt", 6),
          ("tt", 7),
          ("gti", 8),
          ("np", 9),
          ("nai", 10),
          ("ssn", 11),
          ("pid", 12),
          ("network", 13),
          ("ruleset", 14))
    )

_CmlrSubTriggerParameters_Type.__name__ = "Bits"
_CmlrSubTriggerParameters_Object = MibTableColumn
cmlrSubTriggerParameters = _CmlrSubTriggerParameters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 2),
    _CmlrSubTriggerParameters_Type()
)
cmlrSubTriggerParameters.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrSubTriggerParameters.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerParameters.setDescription("The following options define the source and processing of sub-triggers(secondary trigger). 'block' : Indicates that message signal units will be dropped when they match the specified secondary trigger. 'continue' : Indicates that message signal units will be processed by the normal SCCP routing. The continue, block and ruleset are mutually exclusive. 'matchAll': Indicates the secondary trigger will match all message signal unit. 'cdpa' : Indicates that the secondary trigger is found within the SCCP called party address field(cdpa). 'cgpa' : Indicates that the secondary trigger is found within the SCCP calling party address field(cgpa). 'pc' : Indicates that the secondary trigger will be matched if it contains the specified point-code. The point-code within the SCCP Cdpa or CgPa will be inspected first. If the point code is not present, then the DPC in the routing label is used if CdPA, and the OPC is used for CgPA. 'gt' : Indicates that the Cgpa or CdPA secondary trigger is to be applied to packet when routing indicator specifies global title translation(RI=GT). 'tt' : Indicates that the translation type has been specified in the cmlrSubTriggerTransType object. 'gti' : Indicates that the global title indicator has been specified in the cmlrSubTriggerGti object. 'np' : Indicates that the numbering plan has been specified in the cmlrSubTriggerNp object. 'nai' : Indicates that the nature of specified address has been specified in the cmlrSubTriggerNai object. 'ssn' : Indicates that the subsystem number has been in the cmlrSubTriggerSsn object. 'network' : Indicates the network name has been specified in the cmlrSubTriggerNetwork object. 'ruleset' : Indicates the set of rules to be processed as specified in the cmlrSubTriggerRuleset object.")


class _CmlrSubTriggerGt_Type(CItpTcGtaLongDisplay):
    """Custom type cmlrSubTriggerGt based on CItpTcGtaLongDisplay"""
    defaultHexValue = ""


_CmlrSubTriggerGt_Type.__name__ = "CItpTcGtaLongDisplay"
_CmlrSubTriggerGt_Object = MibTableColumn
cmlrSubTriggerGt = _CmlrSubTriggerGt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 4),
    _CmlrSubTriggerGt_Type()
)
cmlrSubTriggerGt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrSubTriggerGt.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerGt.setDescription("The global title address to be matched when either the 'cdpa' or 'cgpa' bits are set in the cmlrSubTriggerParameters object. This object will return a string of zero length when the cmlrSubTriggerParameters 'pc' bit is set.")


class _CmlrSubTriggerTransType_Type(CgsccpGttTransType):
    """Custom type cmlrSubTriggerTransType based on CgsccpGttTransType"""
    defaultValue = 0


_CmlrSubTriggerTransType_Type.__name__ = "CgsccpGttTransType"
_CmlrSubTriggerTransType_Object = MibTableColumn
cmlrSubTriggerTransType = _CmlrSubTriggerTransType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 5),
    _CmlrSubTriggerTransType_Type()
)
cmlrSubTriggerTransType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrSubTriggerTransType.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerTransType.setDescription("The translation type specified within the address in the message signal unit. This object will default to value based on variant unless the 'tt' bit is set in cmlrSubTriggerParameters object.")


class _CmlrSubTriggerGti_Type(CgsccpGttGlobalTitleInd):
    """Custom type cmlrSubTriggerGti based on CgsccpGttGlobalTitleInd"""
    defaultValue = 0


_CmlrSubTriggerGti_Type.__name__ = "CgsccpGttGlobalTitleInd"
_CmlrSubTriggerGti_Object = MibTableColumn
cmlrSubTriggerGti = _CmlrSubTriggerGti_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 6),
    _CmlrSubTriggerGti_Type()
)
cmlrSubTriggerGti.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrSubTriggerGti.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerGti.setDescription("The global title indicator value for the global tile address specified within the message signal unit. This object will default to value based on variant unless the 'gti' bit is set in cmlrSubTriggerParameters object.")


class _CmlrSubTriggerNp_Type(CItpTcNumberingPlan):
    """Custom type cmlrSubTriggerNp based on CItpTcNumberingPlan"""
    defaultValue = 0


_CmlrSubTriggerNp_Type.__name__ = "CItpTcNumberingPlan"
_CmlrSubTriggerNp_Object = MibTableColumn
cmlrSubTriggerNp = _CmlrSubTriggerNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 7),
    _CmlrSubTriggerNp_Type()
)
cmlrSubTriggerNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrSubTriggerNp.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerNp.setDescription("The numbering plan of the specified global title address. This object will default to value based on variant unless the 'np' bit is set in cmlrSubTriggerParameters object.")


class _CmlrSubTriggerNai_Type(CItpTcNAI):
    """Custom type cmlrSubTriggerNai based on CItpTcNAI"""
    defaultValue = 0


_CmlrSubTriggerNai_Type.__name__ = "CItpTcNAI"
_CmlrSubTriggerNai_Object = MibTableColumn
cmlrSubTriggerNai = _CmlrSubTriggerNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 8),
    _CmlrSubTriggerNai_Type()
)
cmlrSubTriggerNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrSubTriggerNai.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerNai.setDescription("The nature of specified address. This object will default to value based on variant unless the 'nai' bit is set in cmlrSubTriggerParameters object.")


class _CmlrSubTriggerPc_Type(CItpTcPointCode):
    """Custom type cmlrSubTriggerPc based on CItpTcPointCode"""
    defaultValue = 0


_CmlrSubTriggerPc_Type.__name__ = "CItpTcPointCode"
_CmlrSubTriggerPc_Object = MibTableColumn
cmlrSubTriggerPc = _CmlrSubTriggerPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 9),
    _CmlrSubTriggerPc_Type()
)
cmlrSubTriggerPc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrSubTriggerPc.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerPc.setDescription("The point-code in variant-specific format. This object only has meaning when the 'pc' bit is set in the cmlrSubTriggerParameters object.")


class _CmlrSubTriggerSsn_Type(CItpTcSubSystemNumber):
    """Custom type cmlrSubTriggerSsn based on CItpTcSubSystemNumber"""
    defaultValue = 0


_CmlrSubTriggerSsn_Type.__name__ = "CItpTcSubSystemNumber"
_CmlrSubTriggerSsn_Object = MibTableColumn
cmlrSubTriggerSsn = _CmlrSubTriggerSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 10),
    _CmlrSubTriggerSsn_Type()
)
cmlrSubTriggerSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrSubTriggerSsn.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerSsn.setDescription("The subsystem number to be matched when the when the 'pc' bit is set in the cmlrSubTriggerParameters object.")


class _CmlrSubTriggerNetwork_Type(CItpTcNetworkName):
    """Custom type cmlrSubTriggerNetwork based on CItpTcNetworkName"""
    defaultHexValue = ""


_CmlrSubTriggerNetwork_Type.__name__ = "CItpTcNetworkName"
_CmlrSubTriggerNetwork_Object = MibTableColumn
cmlrSubTriggerNetwork = _CmlrSubTriggerNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 11),
    _CmlrSubTriggerNetwork_Type()
)
cmlrSubTriggerNetwork.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrSubTriggerNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerNetwork.setDescription("The network name is used to indicate the network in which the ruleset will be invoked. This object only has meaning when the 'network' bit is set in the cmlrSubTriggerParameters object.")


class _CmlrSubTriggerRuleset_Type(CmlrRuleSetName):
    """Custom type cmlrSubTriggerRuleset based on CmlrRuleSetName"""
    defaultHexValue = ""


_CmlrSubTriggerRuleset_Type.__name__ = "CmlrRuleSetName"
_CmlrSubTriggerRuleset_Object = MibTableColumn
cmlrSubTriggerRuleset = _CmlrSubTriggerRuleset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 12),
    _CmlrSubTriggerRuleset_Type()
)
cmlrSubTriggerRuleset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrSubTriggerRuleset.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerRuleset.setDescription("Specifies the ruleset table that should be used if the trigger is matched and not overruled by a secondary trigger ruleset. This object only has meaning when the 'ruleset' bit is set in the cmlrSubTriggerParameters object.")
_CmlrSubTriggerMatchCounts_Type = Counter32
_CmlrSubTriggerMatchCounts_Object = MibTableColumn
cmlrSubTriggerMatchCounts = _CmlrSubTriggerMatchCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 13),
    _CmlrSubTriggerMatchCounts_Type()
)
cmlrSubTriggerMatchCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrSubTriggerMatchCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerMatchCounts.setDescription("Count of the number of times secondary trigger was matched.")
_CmlrSubTriggerRowStatus_Type = RowStatus
_CmlrSubTriggerRowStatus_Object = MibTableColumn
cmlrSubTriggerRowStatus = _CmlrSubTriggerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 3, 1, 14),
    _CmlrSubTriggerRowStatus_Type()
)
cmlrSubTriggerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrSubTriggerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmlrSubTriggerRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cmlrSubTriggerTable following the RowStatus textual convention.")
_CmlrAddressTable_Object = MibTable
cmlrAddressTable = _CmlrAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4)
)
if mibBuilder.loadTexts:
    cmlrAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressTable.setDescription("A table used to create a collection of addresses that can be searched for exact or best matches. Entries are added to this table via cmlrAddressRowStatus in accordance with the RowStatus convention.")
_CmlrAddressTableEntry_Object = MibTableRow
cmlrAddressTableEntry = _CmlrAddressTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1)
)
cmlrAddressTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrAddressTableName"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrAddressType"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrAddressDigits"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrAddressExactMatch"),
)
if mibBuilder.loadTexts:
    cmlrAddressTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressTableEntry.setDescription("Each entry in the cmlrAddressTable is used to search for matches within a messages signalling unit. Message signalling that match a particular rule can be directed to cmlrAddressTable to allow MSU to be directed or modified based on address information. The table is searched using information specified in the rule in cmlrRuleTable Table.")
_CmlrAddressTableName_Type = CmlrName
_CmlrAddressTableName_Object = MibTableColumn
cmlrAddressTableName = _CmlrAddressTableName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 1),
    _CmlrAddressTableName_Type()
)
cmlrAddressTableName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmlrAddressTableName.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressTableName.setDescription("A name used to define a collection of addresses used to route and modify messages signalling units.")
_CmlrAddressType_Type = CmlrAddressType
_CmlrAddressType_Object = MibTableColumn
cmlrAddressType = _CmlrAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 2),
    _CmlrAddressType_Type()
)
cmlrAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmlrAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressType.setDescription("The type of addresses in the address tables. The different types will be used to determine how to format and convert cmlrAddressDigits.")
_CmlrAddressDigits_Type = CmlrAddressDigits
_CmlrAddressDigits_Object = MibTableColumn
cmlrAddressDigits = _CmlrAddressDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 3),
    _CmlrAddressDigits_Type()
)
cmlrAddressDigits.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmlrAddressDigits.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressDigits.setDescription("The digits of the address in following formats as indicated by cmlrAddressType object. 'hexadecimal' - The digits are hexadecimal digits specified in ASCII as follows. '0123456789ABCDEF'")
_CmlrAddressExactMatch_Type = TruthValue
_CmlrAddressExactMatch_Object = MibTableColumn
cmlrAddressExactMatch = _CmlrAddressExactMatch_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 4),
    _CmlrAddressExactMatch_Type()
)
cmlrAddressExactMatch.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmlrAddressExactMatch.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressExactMatch.setDescription("This object indicates that the address specified by cmlrAddressDigits object must exactly match value in message signalling unit. 'true' - Exact match is specified. 'false' - Best match is specified.")


class _CmlrAddressResultParameters_Type(CmlrResultParameters):
    """Custom type cmlrAddressResultParameters based on CmlrResultParameters"""
    defaultBinValue = "0"


_CmlrAddressResultParameters_Type.__name__ = "CmlrResultParameters"
_CmlrAddressResultParameters_Object = MibTableColumn
cmlrAddressResultParameters = _CmlrAddressResultParameters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 5),
    _CmlrAddressResultParameters_Type()
)
cmlrAddressResultParameters.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrAddressResultParameters.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressResultParameters.setDescription("Many of the result parameter used in the processing of address table have default values. These values are determined by a combination of variant and operation type. This object will be provide information which parameter used in setting results have been specified as follows. 'network' : cmlrAddressSetResultNetwork 'octet' : cmlrAddressSetResultOctet 'tranType' : cmlrAddressResultTransType 'gti' : cmlrAddressResultGti 'np' : cmlrAddressResultNp 'nai' : cmlrAddressResultNai 'pc' : cmlrAddressResultPc 'ssn' : cmlrAddressResultSsn")
_CmlrAddressResultNetwork_Type = CItpTcNetworkName
_CmlrAddressResultNetwork_Object = MibTableColumn
cmlrAddressResultNetwork = _CmlrAddressResultNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 6),
    _CmlrAddressResultNetwork_Type()
)
cmlrAddressResultNetwork.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrAddressResultNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressResultNetwork.setDescription("The network name is used to indicate the network in which the result operation will be performed.")


class _CmlrAddressResultType_Type(CmlrResultType):
    """Custom type cmlrAddressResultType based on CmlrResultType"""
    defaultValue = 1


_CmlrAddressResultType_Type.__name__ = "CmlrResultType"
_CmlrAddressResultType_Object = MibTableColumn
cmlrAddressResultType = _CmlrAddressResultType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 7),
    _CmlrAddressResultType_Type()
)
cmlrAddressResultType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrAddressResultType.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressResultType.setDescription("Specified the type of information to be placed into the message signal unit or how the it will be processed.")


class _CmlrAddressResultOctet_Type(CmlrResultOctet):
    """Custom type cmlrAddressResultOctet based on CmlrResultOctet"""
    defaultHexValue = ""


_CmlrAddressResultOctet_Type.__name__ = "CmlrResultOctet"
_CmlrAddressResultOctet_Object = MibTableColumn
cmlrAddressResultOctet = _CmlrAddressResultOctet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 8),
    _CmlrAddressResultOctet_Type()
)
cmlrAddressResultOctet.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrAddressResultOctet.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressResultOctet.setDescription("Information to be placed in the message signal unit based on the value specified by the cmlrAddressSetResultType object. When the cmlrAddressSetResultType object is set to 'pc' or 'none' this object will not be used in the result processing and will have a length of zero.")


class _CmlrAddressResultTransType_Type(CgsccpGttTransType):
    """Custom type cmlrAddressResultTransType based on CgsccpGttTransType"""
    defaultValue = 0


_CmlrAddressResultTransType_Type.__name__ = "CgsccpGttTransType"
_CmlrAddressResultTransType_Object = MibTableColumn
cmlrAddressResultTransType = _CmlrAddressResultTransType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 9),
    _CmlrAddressResultTransType_Type()
)
cmlrAddressResultTransType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrAddressResultTransType.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressResultTransType.setDescription("The translation type specified within the address in the message signal unit. This object only applies when the cmlrAddressSetResultType is set to 'gt' value.")


class _CmlrAddressResultGti_Type(CgsccpGttGlobalTitleInd):
    """Custom type cmlrAddressResultGti based on CgsccpGttGlobalTitleInd"""
    defaultValue = 0


_CmlrAddressResultGti_Type.__name__ = "CgsccpGttGlobalTitleInd"
_CmlrAddressResultGti_Object = MibTableColumn
cmlrAddressResultGti = _CmlrAddressResultGti_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 10),
    _CmlrAddressResultGti_Type()
)
cmlrAddressResultGti.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrAddressResultGti.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressResultGti.setDescription("The global title indicator value for the global tile address specified within the message signal unit. This object only applies when the cmlrAddressSetResultType is set to 'gt' value.")


class _CmlrAddressResultNp_Type(CItpTcNumberingPlan):
    """Custom type cmlrAddressResultNp based on CItpTcNumberingPlan"""
    defaultValue = 0


_CmlrAddressResultNp_Type.__name__ = "CItpTcNumberingPlan"
_CmlrAddressResultNp_Object = MibTableColumn
cmlrAddressResultNp = _CmlrAddressResultNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 11),
    _CmlrAddressResultNp_Type()
)
cmlrAddressResultNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrAddressResultNp.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressResultNp.setDescription("The numbering plan for the global tile address specified within the message signal unit. This object only applies when the cmlrAddressSetResultType is set to 'gt' value.")


class _CmlrAddressResultNai_Type(CItpTcNAI):
    """Custom type cmlrAddressResultNai based on CItpTcNAI"""
    defaultValue = 0


_CmlrAddressResultNai_Type.__name__ = "CItpTcNAI"
_CmlrAddressResultNai_Object = MibTableColumn
cmlrAddressResultNai = _CmlrAddressResultNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 12),
    _CmlrAddressResultNai_Type()
)
cmlrAddressResultNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrAddressResultNai.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressResultNai.setDescription("The nature of specified address for the global tile address specified within the message signal unit. This object only applies when the cmlrAddressSetResultType is set to 'gt' value.")


class _CmlrAddressResultPc_Type(CItpTcPointCode):
    """Custom type cmlrAddressResultPc based on CItpTcPointCode"""
    defaultValue = 0


_CmlrAddressResultPc_Type.__name__ = "CItpTcPointCode"
_CmlrAddressResultPc_Object = MibTableColumn
cmlrAddressResultPc = _CmlrAddressResultPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 13),
    _CmlrAddressResultPc_Type()
)
cmlrAddressResultPc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrAddressResultPc.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressResultPc.setDescription("The point-code to be place in the message signal unit. This object only applies when the cmlrAddressResultType is set to 'pc' value.")


class _CmlrAddressResultSsn_Type(CItpTcSubSystemNumber):
    """Custom type cmlrAddressResultSsn based on CItpTcSubSystemNumber"""
    defaultValue = 0


_CmlrAddressResultSsn_Type.__name__ = "CItpTcSubSystemNumber"
_CmlrAddressResultSsn_Object = MibTableColumn
cmlrAddressResultSsn = _CmlrAddressResultSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 14),
    _CmlrAddressResultSsn_Type()
)
cmlrAddressResultSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrAddressResultSsn.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressResultSsn.setDescription("The subsystem number to be place in the message signal unit. This object only applies when the cmlrAddressResultType is set to 'ssn' value.")
_CmlrAddressMatchCounts_Type = Counter32
_CmlrAddressMatchCounts_Object = MibTableColumn
cmlrAddressMatchCounts = _CmlrAddressMatchCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 15),
    _CmlrAddressMatchCounts_Type()
)
cmlrAddressMatchCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrAddressMatchCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressMatchCounts.setDescription("Count of the number of times address was matched. This counter is only incremented when rule matches.")
_CmlrAddressRowStatus_Type = RowStatus
_CmlrAddressRowStatus_Object = MibTableColumn
cmlrAddressRowStatus = _CmlrAddressRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 4, 1, 16),
    _CmlrAddressRowStatus_Type()
)
cmlrAddressRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrAddressRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmlrAddressRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cmlrAddressTable following the RowStatus textual convention.")
_CmlrRuleSetTable_Object = MibTable
cmlrRuleSetTable = _CmlrRuleSetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 5)
)
if mibBuilder.loadTexts:
    cmlrRuleSetTable.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleSetTable.setDescription("A table that is used to specify attributes of an application-layer message to be matched and the resulting behavior for handling the message. Entries are added to this table via cmlrRuleSetRowStatus in accordance with the RowStatus convention.")
_CmlrRuleSetTableEntry_Object = MibTableRow
cmlrRuleSetTableEntry = _CmlrRuleSetTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 5, 1)
)
cmlrRuleSetTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrRuleSetName"),
)
if mibBuilder.loadTexts:
    cmlrRuleSetTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleSetTableEntry.setDescription("Each entry in this table represents a set of addresses used to perform non-standard routing of messages signalling units..")
_CmlrRuleSetName_Type = CmlrRuleSetName
_CmlrRuleSetName_Object = MibTableColumn
cmlrRuleSetName = _CmlrRuleSetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 5, 1, 1),
    _CmlrRuleSetName_Type()
)
cmlrRuleSetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmlrRuleSetName.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleSetName.setDescription("A name used to define a set rules used to transform traffic.")


class _CmlrRuleSetSegmented_Type(TruthValue):
    """Custom type cmlrRuleSetSegmented based on TruthValue"""
    defaultValue = 2


_CmlrRuleSetSegmented_Type.__name__ = "TruthValue"
_CmlrRuleSetSegmented_Object = MibTableColumn
cmlrRuleSetSegmented = _CmlrRuleSetSegmented_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 5, 1, 2),
    _CmlrRuleSetSegmented_Type()
)
cmlrRuleSetSegmented.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleSetSegmented.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleSetSegmented.setDescription("This object indicates whether segmented messages will be processed by rules contained in this ruleset. 'true' - Segmented messages will be processed. 'false' - Segmented messages will not be processed.")


class _CmlrRuleSetProtocol_Type(CmlrRuleProtocol):
    """Custom type cmlrRuleSetProtocol based on CmlrRuleProtocol"""
    defaultValue = 2


_CmlrRuleSetProtocol_Type.__name__ = "CmlrRuleProtocol"
_CmlrRuleSetProtocol_Object = MibTableColumn
cmlrRuleSetProtocol = _CmlrRuleSetProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 5, 1, 3),
    _CmlrRuleSetProtocol_Type()
)
cmlrRuleSetProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleSetProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleSetProtocol.setDescription("The object is used to establish a default protocol type for all rules within the rule set. If this object is set to 'none' will default to protocol specified by variant.")


class _CmlrRuleSetSearchType_Type(Integer32):
    """Custom type cmlrRuleSetSearchType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("seq", 1),
          ("bestMatch", 2))
    )


_CmlrRuleSetSearchType_Type.__name__ = "Integer32"
_CmlrRuleSetSearchType_Object = MibTableColumn
cmlrRuleSetSearchType = _CmlrRuleSetSearchType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 5, 1, 4),
    _CmlrRuleSetSearchType_Type()
)
cmlrRuleSetSearchType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleSetSearchType.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleSetSearchType.setDescription(" Defines how the rules with the ruleset will be search as follows. 'seq' : Rules will be processed in ascending order based on the value of the cmlrRuleNumber object 'bestMatch' : Rules will be processed using a combination of operation and order number to reduce cost of locating rule providing best match.")


class _CmlrRuleSetStartDateAndTime_Type(DateAndTime):
    """Custom type cmlrRuleSetStartDateAndTime based on DateAndTime"""
    defaultHexValue = "0000000000000000"


_CmlrRuleSetStartDateAndTime_Type.__name__ = "DateAndTime"
_CmlrRuleSetStartDateAndTime_Object = MibTableColumn
cmlrRuleSetStartDateAndTime = _CmlrRuleSetStartDateAndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 5, 1, 5),
    _CmlrRuleSetStartDateAndTime_Type()
)
cmlrRuleSetStartDateAndTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleSetStartDateAndTime.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleSetStartDateAndTime.setDescription("The local date and time when this trigger and sub-triggers will become active. When the value is null then the cmlrInstStartDateAndTime does not apply. ")


class _CmlrRuleSetEndDateAndTime_Type(DateAndTime):
    """Custom type cmlrRuleSetEndDateAndTime based on DateAndTime"""
    defaultHexValue = "0000000000000000"


_CmlrRuleSetEndDateAndTime_Type.__name__ = "DateAndTime"
_CmlrRuleSetEndDateAndTime_Object = MibTableColumn
cmlrRuleSetEndDateAndTime = _CmlrRuleSetEndDateAndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 5, 1, 6),
    _CmlrRuleSetEndDateAndTime_Type()
)
cmlrRuleSetEndDateAndTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleSetEndDateAndTime.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleSetEndDateAndTime.setDescription("The local date and time this trigger and sub-triggers will become inactive. When the value is null then the cmlrInstEndDateAndTime does not apply. ")
_CmlrRuleSetRowStatus_Type = RowStatus
_CmlrRuleSetRowStatus_Object = MibTableColumn
cmlrRuleSetRowStatus = _CmlrRuleSetRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 5, 1, 7),
    _CmlrRuleSetRowStatus_Type()
)
cmlrRuleSetRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleSetRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleSetRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cmlrRuleSetTable following the RowStatus textual convention.")
_CmlrRuleTable_Object = MibTable
cmlrRuleTable = _CmlrRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6)
)
if mibBuilder.loadTexts:
    cmlrRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleTable.setDescription("A table that is used to specify attributes of an application-layer message to be matched and the resulting behavior for handling the message. Entries are added to this table via cmlrRuleRowStatus in accordance with the RowStatus convention.")
_CmlrRuleTableEntry_Object = MibTableRow
cmlrRuleTableEntry = _CmlrRuleTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1)
)
cmlrRuleTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrRuleSetName"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrRuleNumber"),
)
if mibBuilder.loadTexts:
    cmlrRuleTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleTableEntry.setDescription("Entries in this table are searched in the specified order defined but cmlrRuleNumber object ----------------------------------- | operation | ANSI-41 | GSP-MAP | -----------------------------------| | alertsc | | X | | smdpp | X | | | sms-mo | | X | | sms-mt | | X | | smsnot | X | | | smsreq | X | | | sri-sm | | X | ---------- ------------------------- Rule parameters by operation ---------------------------------------------- | operation | sme | smsc | | |port| | |---------|---------| | |----| | |dest|orig|orig|dest|pid|tid|dest| ---------------------------------------------| | smdPp | X | X | | | | X | | | smsReq | X | | | | | X | | | smsNotify | X | | | | | X | | | smsMo | X | X | | X | X | | X | | smsMt | X | X | X | | X | | X | | sriSm | X | | X | | | | | | altertSc | X | | | X | | | | | all | | | | | | | | ---------------------------------------------- Parameters format by operation ------------------------------------------------------------ | operation |digit | | | | |length|dest-sme-addr-type |dest-sme-addr-type| ------------------------------------------------------------ |alertSc |1-16 |noa/np defaults to | specific np/noa | | | |International/E.164 | | | | | | | |smdPp |1-20 | | | | | | | | |smsMo |1-20 |noa/np defaults to | specific np/noa | | | |International/E.164 | | | | | | | |smsMt |1-20 |noa/np defaults to | specific np/noa | | | |International/E.164 | | | | | | | |smsNotif |1-20 | | | | | | | | |smsReq |1-20 | | | | | | | | |sriSm |1-16 |noa/np defaults to | specific np/noa | | | |International/E.164 | | | | | | | ------------------------------------------------------------ ")
_CmlrRuleNumber_Type = CmlrId
_CmlrRuleNumber_Object = MibTableColumn
cmlrRuleNumber = _CmlrRuleNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 1),
    _CmlrRuleNumber_Type()
)
cmlrRuleNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmlrRuleNumber.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleNumber.setDescription("This object specifies the index for a list of secondary triggers specified per routing table. The trigger will be processed in ascending order.")


class _CmlrRuleOperationType_Type(Integer32):
    """Custom type cmlrRuleOperationType based on Integer32"""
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
              255)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("alertSc", 1),
          ("smdPp", 2),
          ("smsMo", 3),
          ("smsMt", 4),
          ("smsReg", 5),
          ("sriSm", 6),
          ("smsNotify", 7),
          ("all", 255))
    )


_CmlrRuleOperationType_Type.__name__ = "Integer32"
_CmlrRuleOperationType_Object = MibTableColumn
cmlrRuleOperationType = _CmlrRuleOperationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 2),
    _CmlrRuleOperationType_Type()
)
cmlrRuleOperationType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOperationType.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOperationType.setDescription("The list of possible operation types. 'unknown' : undefined operation type. 'alertSc' : Used to identify AlertServiceCenter request messages in GSM MAP. 'smdPp' : Used to identify SMS DeliveryPointToPoint request messages for the GSM MAP and ANSI-41. 'smsMo' : Used to identify SMS MO request messages for the GSM MAP and ANSI-41. 'smsMt' : Used to identify SMS MT request messages for the GSM MAP and ANSI-41. 'smsReq' : Used to identify the SMSRequest request messages within ANSI-41. 'sriSm' : Used to identify SRI SM request messages in GSM MAP and SMSRequest messages in ANSI-41. 'smsNotify' : Used to identify Alert Service Center messages in GSM MAP and SMSNotification messages in ANSI-41. 'all' : Used to identify a match of any valid operation code.")
_CmlrRuleProtocol_Type = CmlrRuleProtocol
_CmlrRuleProtocol_Object = MibTableColumn
cmlrRuleProtocol = _CmlrRuleProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 3),
    _CmlrRuleProtocol_Type()
)
cmlrRuleProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleProtocol.setDescription("Protocol used to examine message. 'none' : Will use protocol specified in cmlrRuleSetProtocol object. 'gsmMap' : Global system for mobile communications Mobile Application Part operations should be matched by this rule. 'is41' : Indicates that only ANSI-41 operations should be matched by this rule.")


class _CmlrRuleInputParameters_Type(Bits):
    """Custom type cmlrRuleInputParameters based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("destPort", 0),
          ("destSmeGta", 1),
          ("destSmeExact", 2),
          ("destSmeNai", 3),
          ("destSmeNp", 4),
          ("destSmeImsi", 5),
          ("destSmeMin", 6),
          ("destSmscGta", 7),
          ("destSmscExact", 8),
          ("destSmscNai", 9),
          ("destSmscNp", 10),
          ("origSmeGta", 11),
          ("origSmeExact", 12),
          ("origSmeNai", 13),
          ("origSmeNp", 14),
          ("origSmscGta", 15),
          ("origSmscExact", 16),
          ("origSmscNai", 17),
          ("origSmscNp", 18),
          ("pid", 19),
          ("tid", 20),
          ("default", 21),
          ("destSmeTable", 22),
          ("origSmeTable", 23),
          ("destSmeMinDigits", 24),
          ("destSmeMaxDigits", 25),
          ("destSmeTableImsi", 26),
          ("destSmeTableNai", 27),
          ("destSmeTableNp", 28),
          ("destSmscMinDigits", 29),
          ("destSmscMaxDigits", 30),
          ("origSmeMinDigits", 31),
          ("origSmeMaxDigits", 32),
          ("origSmeTableNai", 33),
          ("origSmeTableNp", 34),
          ("origImsiGta", 35),
          ("origImsiExact", 36),
          ("origImsiNai", 37),
          ("origImsiNp", 38),
          ("origImsiMinDigits", 39),
          ("origImsiMaxDigits", 40),
          ("origImsiUnknown", 41),
          ("origImsiTable", 42),
          ("origSmscMinDigits", 43),
          ("origSmscMaxDigits", 44),
          ("multiMessageDialog", 45))
    )

_CmlrRuleInputParameters_Type.__name__ = "Bits"
_CmlrRuleInputParameters_Object = MibTableColumn
cmlrRuleInputParameters = _CmlrRuleInputParameters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 4),
    _CmlrRuleInputParameters_Type()
)
cmlrRuleInputParameters.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleInputParameters.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleInputParameters.setDescription("Many of the parameter used in the processing of rules have default values. These values are determined by a combination of variant and operation type. This object will be provide information which parameter has been specified as follows. 'destPort' : Indicates that the destination Port number is specified in the cmlrRuleDestPort object. 'destSmeGta' : Indicates that a global title address is specified in the cmlrRuleDestSmeGta object. 'destSmeExact': Indicates that the cmlrRuleDestSmeGta address must be an exact match. 'destSmeNai' : Indicates that the nature of specified address is specified in the cmlrRuleDestSmeNai object. 'destSmeNp' : Indicates that the numbering plan is specified in the cmlrRuleDestSmeNp object. 'destSmeImsi' : Indicates that the address specified in the International Mobile Subscriber Identification address. This indicator applies to the cmlrRuleDestSmeGta object. 'destSmeMin' : Indicates that the address specified in the Mobile Identification Number. This indicator applies to the cmlrRuleDestSmeGta object. 'destSmscGta' : Indicates that a global title address is specified in the cmlrRuleDestSmscGta object. 'destSmscExact':Indicates that the cmlrRuleDestSmscGta address must be an exact match. 'destSmscNai' : Indicates that the nature of specified address is specified in the cmlrRuleDestSmscNai object. 'destSmscNp' : Indicates that the numbering plan is specified in the cmlrRuleDestSmscNp object. 'origSmeGta' : Indicates that a global title address is specified in the cmlrRuleOrigSmeGta object. 'origSmeExact': Indicates that the cmlrRuleOrigSmeGta address must be an exact match. 'origSmeNai' : Indicates that the nature of specified address is specified in the cmlrRuleOrigSmeNai object. 'origSmeNp' : Indicates that the numbering plan is specified in the cmlrRuleOrigSmeNp object. 'origSmscGta' : Indicates that a global title address is specified in the cmlrRuleOrigSmscGta object. 'origSmscExact':Indicates that the cmlrRuleOrigSmeGta address must be an exact match. 'origSmscNai' : Indicates that the nature of specified address is specified in the cmlrRuleOrigSmscNai object. 'origSmscNp' : Indicates that the numbering plan is specified in the cmlrRuleOrigSmscNp object. 'pid' : Indicates that the Protocol Identifier has been specified in the cmlrRuleProtocolId object. 'tid' : Indicates that the Teleservice Identifier has been specified in the cmlrRuleTeleserviceId object. 'default' : Indicates the processing of messages that match the specified operation_name only. 'destSmeTable': A table of destination short message entity addresses. The name of the table is specified in the cmlrRuleAddressTable object. 'origSmeTable': A table of origination short message entity addresses. The name of the table is specified in the cmlrRuleOrigAddressTable object. 'destSmeMinDigits' : Minimum number global title address digits specified in the cmlrRuleDestSmeGta object using the cmlrRuleDestSmeMinDigits object. 'destSmeMaxDigits' : Maximum number global title address digits specified in the cmlrRuleDestSmeGta object using the cmlrRuleDestSmeMaxDigits object. 'destSmeTableImsi' : Indicates that the addresses specified in the cmlrRuleAddressTable are International Mobile Subscriber Identification addresses. 'destSmeTableNai' : Indicates that the all nature of specified address is specified in the cmlrRuleDestSmeTableNai object. 'destSmeTableNp' : Indicates that the numbering plan is specified in the cmlrRuleDestSmeTableNp object. 'destSmscMinDigits' : Minimum number global title address digits specified in the cmlrRuleDestSmscGta object using the cmlrRuleDestSmscMinDigits object. 'destSmscMaxDigits' : Maximum number global title address digits specified in the cmlrRuleDestSmscGta object using the cmlrRuleDestSmscMaxDigits object. 'origSmeMinDigits' : Minimum number global title address digits specified in the cmlrRuleOrigSmeGta object using the cmlrRuleOrigSmeMinDigits object. 'origSmeMaxDigits' : Maximum number global title address digits specified in the cmlrRuleOrigSmeGta object using the cmlrRuleOrigSmeMaxDigits object. 'origSmeTableNai' : Indicates that the all nature of specified address is specified in the cmlrRuleOrigSmeTableNai object. 'origSmeTableNp' : Indicates that the numbering plan is specified in the cmlrRuleOrigSmeTableNp object. 'origImsiGta' : Indicates that a global title address is specified in the cmlrRuleDestSmeGta object. 'origImsiExact' : Indicates that the cmlrRuleDestSmeGta address must be an exact match. 'origImsiNai' : Indicates that the nature of specified address is specified in the cmlrRuleDestSmeNai object. 'origImsiNp' : Indicates that the numbering plan is specified in the cmlrRuleDestSmeNp object. 'origImsiMinDigits' : Minimum number global title address digits specified in the cmlrRuleOrigImsiGta object using the cmlrRuleOrigImsiMinDigits object. 'origImsiMaxDigits' : Maximum number global title address digits specified in the cmlrRuleOrigImsiGta object using the cmlrRuleOrigImsiMaxDigits object. 'origImsiUnknown' : Indicates that the rule can match when packets do not contain the origination IMSI address. That is, when the address is unknown or unspecified. The IMSI address is only specified in map version 3. Therefore, the packets using version 1 or 2 when match when this parameter is specified. 'origImsiTable' : A table of origination IMSI addresses. The name of the table is specified in the cmlrRuleOrigImsiTable object. 'origSmscMinDigits' : Minimum number global title address digits specified in the cmlrRuleOrigSmscGta object using the cmlrRuleOrigSmscMinDigits object. 'origSmscMaxDigits' : Maximum number global title address digits specified in the cmlrRuleOrigSmscGta object using the cmlrRuleOrigSmscMaxDigits object. 'multiMessageDialog' : Indicates that this rules applies to packet that are part of multiple message dialogs.")


class _CmlrRuleDestPort_Type(Unsigned32):
    """Custom type cmlrRuleDestPort based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CmlrRuleDestPort_Type.__name__ = "Unsigned32"
_CmlrRuleDestPort_Object = MibTableColumn
cmlrRuleDestPort = _CmlrRuleDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 5),
    _CmlrRuleDestPort_Type()
)
cmlrRuleDestPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestPort.setDescription("A destination application port number. The value of the port number maps to the values specified in the User Data Header (UDH) of the SMS message. This object only applies when the 'destPort' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleDestSmeGta_Type(CItpTcGtaLongDisplay):
    """Custom type cmlrRuleDestSmeGta based on CItpTcGtaLongDisplay"""
    defaultHexValue = ""


_CmlrRuleDestSmeGta_Type.__name__ = "CItpTcGtaLongDisplay"
_CmlrRuleDestSmeGta_Object = MibTableColumn
cmlrRuleDestSmeGta = _CmlrRuleDestSmeGta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 6),
    _CmlrRuleDestSmeGta_Type()
)
cmlrRuleDestSmeGta.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeGta.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeGta.setDescription("The destination short message entity global title address. When the length of the global title address is zero it specified a wildcard match and all global title will match GTA clause of rule. This object only applies when the 'destSmeGta' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleDestSmeNai_Type(CItpTcNAI):
    """Custom type cmlrRuleDestSmeNai based on CItpTcNAI"""
    defaultValue = 0


_CmlrRuleDestSmeNai_Type.__name__ = "CItpTcNAI"
_CmlrRuleDestSmeNai_Object = MibTableColumn
cmlrRuleDestSmeNai = _CmlrRuleDestSmeNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 7),
    _CmlrRuleDestSmeNai_Type()
)
cmlrRuleDestSmeNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeNai.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeNai.setDescription("The nature of specified address for the destination short message entity global title address specified within the message signal unit. This object only applies when the 'destSmeNai' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleDestSmeNp_Type(CItpTcNumberingPlan):
    """Custom type cmlrRuleDestSmeNp based on CItpTcNumberingPlan"""
    defaultValue = 0


_CmlrRuleDestSmeNp_Type.__name__ = "CItpTcNumberingPlan"
_CmlrRuleDestSmeNp_Object = MibTableColumn
cmlrRuleDestSmeNp = _CmlrRuleDestSmeNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 8),
    _CmlrRuleDestSmeNp_Type()
)
cmlrRuleDestSmeNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeNp.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeNp.setDescription("The numbering plan for the destination short message entity global title address specified within the message signal unit. This object only applies when the 'destSmeNp' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleDestSmscGta_Type(CItpTcGtaLongDisplay):
    """Custom type cmlrRuleDestSmscGta based on CItpTcGtaLongDisplay"""
    defaultHexValue = ""


_CmlrRuleDestSmscGta_Type.__name__ = "CItpTcGtaLongDisplay"
_CmlrRuleDestSmscGta_Object = MibTableColumn
cmlrRuleDestSmscGta = _CmlrRuleDestSmscGta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 9),
    _CmlrRuleDestSmscGta_Type()
)
cmlrRuleDestSmscGta.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestSmscGta.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestSmscGta.setDescription("The destination short message service center global title address. When the length of the global title address is zero it specified a wildcard match and all global title will match GTA clause of rule. This object only applies when the 'destSmscGta' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleDestSmscNai_Type(CItpTcNAI):
    """Custom type cmlrRuleDestSmscNai based on CItpTcNAI"""
    defaultValue = 0


_CmlrRuleDestSmscNai_Type.__name__ = "CItpTcNAI"
_CmlrRuleDestSmscNai_Object = MibTableColumn
cmlrRuleDestSmscNai = _CmlrRuleDestSmscNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 10),
    _CmlrRuleDestSmscNai_Type()
)
cmlrRuleDestSmscNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestSmscNai.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestSmscNai.setDescription("The nature of specified address for the destination short message service center global title address specified within the message signal unit. This object only applies when the 'destSmscNai' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleDestSmscNp_Type(CItpTcNumberingPlan):
    """Custom type cmlrRuleDestSmscNp based on CItpTcNumberingPlan"""
    defaultValue = 0


_CmlrRuleDestSmscNp_Type.__name__ = "CItpTcNumberingPlan"
_CmlrRuleDestSmscNp_Object = MibTableColumn
cmlrRuleDestSmscNp = _CmlrRuleDestSmscNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 11),
    _CmlrRuleDestSmscNp_Type()
)
cmlrRuleDestSmscNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestSmscNp.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestSmscNp.setDescription("The numbering plan for the destination short message service center global title address specified within the message signal unit. This object only applies when the 'destSmscNp' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleOrigSmeGta_Type(CItpTcGtaLongDisplay):
    """Custom type cmlrRuleOrigSmeGta based on CItpTcGtaLongDisplay"""
    defaultHexValue = ""


_CmlrRuleOrigSmeGta_Type.__name__ = "CItpTcGtaLongDisplay"
_CmlrRuleOrigSmeGta_Object = MibTableColumn
cmlrRuleOrigSmeGta = _CmlrRuleOrigSmeGta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 12),
    _CmlrRuleOrigSmeGta_Type()
)
cmlrRuleOrigSmeGta.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeGta.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeGta.setDescription("The origination short message entity global title address. When the length of the global title address is zero it specified a wildcard match and all global title will match GTA clause of rule. This object only applies when the 'origSmeGta' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleOrigSmeNai_Type(CItpTcNAI):
    """Custom type cmlrRuleOrigSmeNai based on CItpTcNAI"""
    defaultValue = 0


_CmlrRuleOrigSmeNai_Type.__name__ = "CItpTcNAI"
_CmlrRuleOrigSmeNai_Object = MibTableColumn
cmlrRuleOrigSmeNai = _CmlrRuleOrigSmeNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 13),
    _CmlrRuleOrigSmeNai_Type()
)
cmlrRuleOrigSmeNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeNai.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeNai.setDescription("The nature of specified address for the origination short message entity global title address specified within the message signal unit. This object only applies when the 'origSmeNai' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleOrigSmeNp_Type(CItpTcNumberingPlan):
    """Custom type cmlrRuleOrigSmeNp based on CItpTcNumberingPlan"""
    defaultValue = 0


_CmlrRuleOrigSmeNp_Type.__name__ = "CItpTcNumberingPlan"
_CmlrRuleOrigSmeNp_Object = MibTableColumn
cmlrRuleOrigSmeNp = _CmlrRuleOrigSmeNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 14),
    _CmlrRuleOrigSmeNp_Type()
)
cmlrRuleOrigSmeNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeNp.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeNp.setDescription("The numbering plan for the origination short message entity global title address specified within the message signal unit. This object only applies when the 'origSmeNp' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleOrigSmscGta_Type(CItpTcGtaLongDisplay):
    """Custom type cmlrRuleOrigSmscGta based on CItpTcGtaLongDisplay"""
    defaultHexValue = ""


_CmlrRuleOrigSmscGta_Type.__name__ = "CItpTcGtaLongDisplay"
_CmlrRuleOrigSmscGta_Object = MibTableColumn
cmlrRuleOrigSmscGta = _CmlrRuleOrigSmscGta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 15),
    _CmlrRuleOrigSmscGta_Type()
)
cmlrRuleOrigSmscGta.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmscGta.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmscGta.setDescription("The origination short message service center global title address. When the length of the global title address is zero it specified a wildcard match and all global title will match GTA clause of rule. This object only applies when the 'origSmscGta' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleOrigSmscNai_Type(CItpTcNAI):
    """Custom type cmlrRuleOrigSmscNai based on CItpTcNAI"""
    defaultValue = 0


_CmlrRuleOrigSmscNai_Type.__name__ = "CItpTcNAI"
_CmlrRuleOrigSmscNai_Object = MibTableColumn
cmlrRuleOrigSmscNai = _CmlrRuleOrigSmscNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 16),
    _CmlrRuleOrigSmscNai_Type()
)
cmlrRuleOrigSmscNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmscNai.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmscNai.setDescription("The nature of specified address for the origination short message service center global title address specified within the message signal unit. This object only applies when the 'origSmscNai' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleOrigSmscNp_Type(CItpTcNumberingPlan):
    """Custom type cmlrRuleOrigSmscNp based on CItpTcNumberingPlan"""
    defaultValue = 0


_CmlrRuleOrigSmscNp_Type.__name__ = "CItpTcNumberingPlan"
_CmlrRuleOrigSmscNp_Object = MibTableColumn
cmlrRuleOrigSmscNp = _CmlrRuleOrigSmscNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 17),
    _CmlrRuleOrigSmscNp_Type()
)
cmlrRuleOrigSmscNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmscNp.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmscNp.setDescription("The numbering plan for the origination short message service center global title address specified within the message signal unit. This object only applies when the 'origSmscNp' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleProtocolId_Type(Unsigned32):
    """Custom type cmlrRuleProtocolId based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CmlrRuleProtocolId_Type.__name__ = "Unsigned32"
_CmlrRuleProtocolId_Object = MibTableColumn
cmlrRuleProtocolId = _CmlrRuleProtocolId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 18),
    _CmlrRuleProtocolId_Type()
)
cmlrRuleProtocolId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleProtocolId.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleProtocolId.setDescription("The protocol identifier value used for the 'smsMo and 'smsMt' operations specified by the cmlrRuleParmsOperationType object. The value of the cmlrRuleParmsMatchPid object maps to the values specified for the TP-PID SMS parameter. This object only applies when the 'pid' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleTeleserviceId_Type(Unsigned32):
    """Custom type cmlrRuleTeleserviceId based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CmlrRuleTeleserviceId_Type.__name__ = "Unsigned32"
_CmlrRuleTeleserviceId_Object = MibTableColumn
cmlrRuleTeleserviceId = _CmlrRuleTeleserviceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 19),
    _CmlrRuleTeleserviceId_Type()
)
cmlrRuleTeleserviceId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleTeleserviceId.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleTeleserviceId.setDescription("The Teleservice identifier value for the following types of operations specified by the cmlrRuleParmsOperationType object. 'smdPp' 'smsMo' 'smsMt' 'smsNotify' The value of the cmlrRuleParmsMatchTid object maps to the values specified for the SMS_TeleserviceIdentifier parameter in ANSI-41. This object only applies when the 'tid' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleAddressTable_Type(CmlrName):
    """Custom type cmlrRuleAddressTable based on CmlrName"""
    defaultHexValue = ""


_CmlrRuleAddressTable_Type.__name__ = "CmlrName"
_CmlrRuleAddressTable_Object = MibTableColumn
cmlrRuleAddressTable = _CmlrRuleAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 20),
    _CmlrRuleAddressTable_Type()
)
cmlrRuleAddressTable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleAddressTable.setDescription("The name of the entry in the cmlrAddressTable that will be searched for matches. The table will be search for the following types of addresses based on values set in the cmlrRuleInputParameters object. This object only applies when the 'destSmeTable' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleResultParameters_Type(CmlrResultParameters):
    """Custom type cmlrRuleResultParameters based on CmlrResultParameters"""
    defaultBinValue = "0"


_CmlrRuleResultParameters_Type.__name__ = "CmlrResultParameters"
_CmlrRuleResultParameters_Object = MibTableColumn
cmlrRuleResultParameters = _CmlrRuleResultParameters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 21),
    _CmlrRuleResultParameters_Type()
)
cmlrRuleResultParameters.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleResultParameters.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleResultParameters.setDescription("Many of the parameter used in the processing of rules have default values. These values are determined by a combination of variant and operation type. This object will be provide information on which parameter have been specified as follows. 'network' : cmlrRuleSetResultNetwork 'octet' : cmlrRuleSetResultOctet 'tranType' : cmlrRuleResultTransType 'gti' : cmlrRuleResultGti 'np' : cmlrRuleResultNp 'nai' : cmlrRuleResultNai 'pc' : cmlrRuleResultPc 'ssn' : cmlrRuleResultSsn")
_CmlrRuleResultNetwork_Type = CItpTcNetworkName
_CmlrRuleResultNetwork_Object = MibTableColumn
cmlrRuleResultNetwork = _CmlrRuleResultNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 22),
    _CmlrRuleResultNetwork_Type()
)
cmlrRuleResultNetwork.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleResultNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleResultNetwork.setDescription("The network name is used to indicate the network in which the result operation will be performed.")


class _CmlrRuleResultType_Type(CmlrResultType):
    """Custom type cmlrRuleResultType based on CmlrResultType"""
    defaultValue = 1


_CmlrRuleResultType_Type.__name__ = "CmlrResultType"
_CmlrRuleResultType_Object = MibTableColumn
cmlrRuleResultType = _CmlrRuleResultType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 23),
    _CmlrRuleResultType_Type()
)
cmlrRuleResultType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleResultType.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleResultType.setDescription("Specified the type of information to be placed into the message signal unit or how the it will be processed.")


class _CmlrRuleResultOctet_Type(CmlrResultOctet):
    """Custom type cmlrRuleResultOctet based on CmlrResultOctet"""
    defaultHexValue = ""


_CmlrRuleResultOctet_Type.__name__ = "CmlrResultOctet"
_CmlrRuleResultOctet_Object = MibTableColumn
cmlrRuleResultOctet = _CmlrRuleResultOctet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 24),
    _CmlrRuleResultOctet_Type()
)
cmlrRuleResultOctet.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleResultOctet.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleResultOctet.setDescription("Information to be placed in the message signal unit based on the value specified by the cmlrRuleSetResultType object. When the cmlrRuleSetResultType object is set to 'pc' or 'none' this object will not be used in the result processing and will have a length of zero.")


class _CmlrRuleResultTransType_Type(CgsccpGttTransType):
    """Custom type cmlrRuleResultTransType based on CgsccpGttTransType"""
    defaultValue = 0


_CmlrRuleResultTransType_Type.__name__ = "CgsccpGttTransType"
_CmlrRuleResultTransType_Object = MibTableColumn
cmlrRuleResultTransType = _CmlrRuleResultTransType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 25),
    _CmlrRuleResultTransType_Type()
)
cmlrRuleResultTransType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleResultTransType.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleResultTransType.setDescription("The translation type specified within the address in the message signal unit. This object only applies when the cmlrRuleSetResultType is set to 'gt' value.")


class _CmlrRuleResultGti_Type(CgsccpGttGlobalTitleInd):
    """Custom type cmlrRuleResultGti based on CgsccpGttGlobalTitleInd"""
    defaultValue = 0


_CmlrRuleResultGti_Type.__name__ = "CgsccpGttGlobalTitleInd"
_CmlrRuleResultGti_Object = MibTableColumn
cmlrRuleResultGti = _CmlrRuleResultGti_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 26),
    _CmlrRuleResultGti_Type()
)
cmlrRuleResultGti.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleResultGti.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleResultGti.setDescription("The global title indicator value for the global tile address specified within the message signal unit. This object only applies when the cmlrRuleSetResultType is set to 'gt' value.")


class _CmlrRuleResultNp_Type(CItpTcNumberingPlan):
    """Custom type cmlrRuleResultNp based on CItpTcNumberingPlan"""
    defaultValue = 0


_CmlrRuleResultNp_Type.__name__ = "CItpTcNumberingPlan"
_CmlrRuleResultNp_Object = MibTableColumn
cmlrRuleResultNp = _CmlrRuleResultNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 27),
    _CmlrRuleResultNp_Type()
)
cmlrRuleResultNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleResultNp.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleResultNp.setDescription("The numbering plan for the global tile address specified within the message signal unit. This object only applies when the cmlrRuleSetResultType is set to 'gt' value.")


class _CmlrRuleResultNai_Type(CItpTcNAI):
    """Custom type cmlrRuleResultNai based on CItpTcNAI"""
    defaultValue = 0


_CmlrRuleResultNai_Type.__name__ = "CItpTcNAI"
_CmlrRuleResultNai_Object = MibTableColumn
cmlrRuleResultNai = _CmlrRuleResultNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 28),
    _CmlrRuleResultNai_Type()
)
cmlrRuleResultNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleResultNai.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleResultNai.setDescription("The nature of specified address for the global tile address specified within the message signal unit. This object only applies when the cmlrRuleSetResultType is set to 'gt' value.")


class _CmlrRuleResultPc_Type(CItpTcPointCode):
    """Custom type cmlrRuleResultPc based on CItpTcPointCode"""
    defaultValue = 0


_CmlrRuleResultPc_Type.__name__ = "CItpTcPointCode"
_CmlrRuleResultPc_Object = MibTableColumn
cmlrRuleResultPc = _CmlrRuleResultPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 29),
    _CmlrRuleResultPc_Type()
)
cmlrRuleResultPc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleResultPc.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleResultPc.setDescription("The point-code to be place in the message signal unit. This object only applies when the cmlrRuleResultType is set to 'pc' value.")


class _CmlrRuleResultSsn_Type(CItpTcSubSystemNumber):
    """Custom type cmlrRuleResultSsn based on CItpTcSubSystemNumber"""
    defaultValue = 0


_CmlrRuleResultSsn_Type.__name__ = "CItpTcSubSystemNumber"
_CmlrRuleResultSsn_Object = MibTableColumn
cmlrRuleResultSsn = _CmlrRuleResultSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 30),
    _CmlrRuleResultSsn_Type()
)
cmlrRuleResultSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleResultSsn.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleResultSsn.setDescription("The subsytem number to be place in the message signal unit. This object only applies when the cmlrRuleResultType is set to 'ssn' value.")
_CmlrRuleMatchCounts_Type = Counter32
_CmlrRuleMatchCounts_Object = MibTableColumn
cmlrRuleMatchCounts = _CmlrRuleMatchCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 31),
    _CmlrRuleMatchCounts_Type()
)
cmlrRuleMatchCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrRuleMatchCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleMatchCounts.setDescription("Count of the number of times this rule was matched.")
_CmlrRuleRowStatus_Type = RowStatus
_CmlrRuleRowStatus_Object = MibTableColumn
cmlrRuleRowStatus = _CmlrRuleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 32),
    _CmlrRuleRowStatus_Type()
)
cmlrRuleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cmlrRuleTable following the RowStatus textual convention.")


class _CmlrRuleOrigAddressTable_Type(CmlrName):
    """Custom type cmlrRuleOrigAddressTable based on CmlrName"""
    defaultHexValue = ""


_CmlrRuleOrigAddressTable_Type.__name__ = "CmlrName"
_CmlrRuleOrigAddressTable_Object = MibTableColumn
cmlrRuleOrigAddressTable = _CmlrRuleOrigAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 33),
    _CmlrRuleOrigAddressTable_Type()
)
cmlrRuleOrigAddressTable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigAddressTable.setDescription("The name of the entry in the cmlrAddressTable that will be searched for matches. The table will be search for the following types of addresses based on values set in the cmlrRuleInputParameters object. This object only applies when the 'origSmeTable' bit is set in the cmlrRuleInputParameters object.")
_CmlrRuleDestSmeMinDigits_Type = CmlrMinimumDigits
_CmlrRuleDestSmeMinDigits_Object = MibTableColumn
cmlrRuleDestSmeMinDigits = _CmlrRuleDestSmeMinDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 34),
    _CmlrRuleDestSmeMinDigits_Type()
)
cmlrRuleDestSmeMinDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeMinDigits.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeMinDigits.setDescription("Specifies the minimum number of digits that the global title address specified by the cmlrRuleDestSmeGta object can contain for rule to match. This object only applies when the 'destSmeMinDigits' bit is set in the cmlrRuleInputParameters object.")
_CmlrRuleDestSmeMaxDigits_Type = CmlrMaximumDigits
_CmlrRuleDestSmeMaxDigits_Object = MibTableColumn
cmlrRuleDestSmeMaxDigits = _CmlrRuleDestSmeMaxDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 35),
    _CmlrRuleDestSmeMaxDigits_Type()
)
cmlrRuleDestSmeMaxDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeMaxDigits.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeMaxDigits.setDescription("Specifies the maximum number of digits that the global title address specified by the cmlrRuleDestSmeGta object can contain for rule to match. This object only applies when the 'destSmeMaxDigits' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleDestSmeTableNai_Type(CItpTcNAI):
    """Custom type cmlrRuleDestSmeTableNai based on CItpTcNAI"""
    defaultValue = 0


_CmlrRuleDestSmeTableNai_Type.__name__ = "CItpTcNAI"
_CmlrRuleDestSmeTableNai_Object = MibTableColumn
cmlrRuleDestSmeTableNai = _CmlrRuleDestSmeTableNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 36),
    _CmlrRuleDestSmeTableNai_Type()
)
cmlrRuleDestSmeTableNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeTableNai.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeTableNai.setDescription("The nature of specified address for the global tile address specified within the message signal unit. This object only applies when the 'destSmeTableNai' bit is set in the cmlrRuleInputParameters object. When operation type, cmlrRuleOperationType is 'smsMt' this object does not apply.")


class _CmlrRuleDestSmeTableNp_Type(CItpTcNumberingPlan):
    """Custom type cmlrRuleDestSmeTableNp based on CItpTcNumberingPlan"""
    defaultValue = 0


_CmlrRuleDestSmeTableNp_Type.__name__ = "CItpTcNumberingPlan"
_CmlrRuleDestSmeTableNp_Object = MibTableColumn
cmlrRuleDestSmeTableNp = _CmlrRuleDestSmeTableNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 37),
    _CmlrRuleDestSmeTableNp_Type()
)
cmlrRuleDestSmeTableNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeTableNp.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestSmeTableNp.setDescription("The numbering plan for the destination short message service center global title address specified within the message signal unit. This object only applies when the 'destSmeTableNp' bit is set in the cmlrRuleInputParameters object. When operation type, cmlrRuleOperationType is 'smsMt' this object does not apply.")
_CmlrRuleDestSmscMinDigits_Type = CmlrMinimumDigits
_CmlrRuleDestSmscMinDigits_Object = MibTableColumn
cmlrRuleDestSmscMinDigits = _CmlrRuleDestSmscMinDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 38),
    _CmlrRuleDestSmscMinDigits_Type()
)
cmlrRuleDestSmscMinDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestSmscMinDigits.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestSmscMinDigits.setDescription("Specifies the minimum number of digits that the global title address specified by the cmlrRuleDestSmscGta object can contain for rule to match. This object only applies when the 'destSmscMinDigits' bit is set in the cmlrRuleInputParameters object.")
_CmlrRuleDestSmscMaxDigits_Type = CmlrMaximumDigits
_CmlrRuleDestSmscMaxDigits_Object = MibTableColumn
cmlrRuleDestSmscMaxDigits = _CmlrRuleDestSmscMaxDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 39),
    _CmlrRuleDestSmscMaxDigits_Type()
)
cmlrRuleDestSmscMaxDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleDestSmscMaxDigits.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleDestSmscMaxDigits.setDescription("Specifies the maximum number of digits that the global title address specified by the cmlrRuleDestSmscGta object can contain for rule to match. This object only applies when the 'destSmscMaxDigits' bit is set in the cmlrRuleInputParameters object.")
_CmlrRuleOrigSmeMinDigits_Type = CmlrMinimumDigits
_CmlrRuleOrigSmeMinDigits_Object = MibTableColumn
cmlrRuleOrigSmeMinDigits = _CmlrRuleOrigSmeMinDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 40),
    _CmlrRuleOrigSmeMinDigits_Type()
)
cmlrRuleOrigSmeMinDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeMinDigits.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeMinDigits.setDescription("Specifies the minimum number of digits that the global title address specified by the cmlrRuleOrigSmeGta object can contain for rule to match. This object only applies when the 'origSmeMinDigits' bit is set in the cmlrRuleInputParameters object.")
_CmlrRuleOrigSmeMaxDigits_Type = CmlrMaximumDigits
_CmlrRuleOrigSmeMaxDigits_Object = MibTableColumn
cmlrRuleOrigSmeMaxDigits = _CmlrRuleOrigSmeMaxDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 41),
    _CmlrRuleOrigSmeMaxDigits_Type()
)
cmlrRuleOrigSmeMaxDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeMaxDigits.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeMaxDigits.setDescription("Specifies the maximum number of digits that the global title address specified by the cmlrRuleOrigSmeGta can contain for rule to match. This object only applies when the 'origSmeMaxDigits' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleOrigSmeTableNai_Type(CItpTcNAI):
    """Custom type cmlrRuleOrigSmeTableNai based on CItpTcNAI"""
    defaultValue = 0


_CmlrRuleOrigSmeTableNai_Type.__name__ = "CItpTcNAI"
_CmlrRuleOrigSmeTableNai_Object = MibTableColumn
cmlrRuleOrigSmeTableNai = _CmlrRuleOrigSmeTableNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 42),
    _CmlrRuleOrigSmeTableNai_Type()
)
cmlrRuleOrigSmeTableNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeTableNai.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeTableNai.setDescription("The nature of specified address for the global tile address specified within the message signal unit. This object only applies when the 'origSmeTableNai' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleOrigSmeTableNp_Type(CItpTcNumberingPlan):
    """Custom type cmlrRuleOrigSmeTableNp based on CItpTcNumberingPlan"""
    defaultValue = 0


_CmlrRuleOrigSmeTableNp_Type.__name__ = "CItpTcNumberingPlan"
_CmlrRuleOrigSmeTableNp_Object = MibTableColumn
cmlrRuleOrigSmeTableNp = _CmlrRuleOrigSmeTableNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 43),
    _CmlrRuleOrigSmeTableNp_Type()
)
cmlrRuleOrigSmeTableNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeTableNp.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmeTableNp.setDescription("The numbering plan for the destination short message service center global title address specified within the message signal unit. This object only applies when the 'origSmeTableNp' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleOrigImsiGta_Type(CItpTcGtaLongDisplay):
    """Custom type cmlrRuleOrigImsiGta based on CItpTcGtaLongDisplay"""
    defaultHexValue = ""


_CmlrRuleOrigImsiGta_Type.__name__ = "CItpTcGtaLongDisplay"
_CmlrRuleOrigImsiGta_Object = MibTableColumn
cmlrRuleOrigImsiGta = _CmlrRuleOrigImsiGta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 44),
    _CmlrRuleOrigImsiGta_Type()
)
cmlrRuleOrigImsiGta.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigImsiGta.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigImsiGta.setDescription("The origination short message entity global title address. When the length of the global title address is zero it specified a wildcard match and all global title will match GTA clause of rule. This object only applies when the 'origImsiGta' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleOrigImsiNai_Type(CItpTcNAI):
    """Custom type cmlrRuleOrigImsiNai based on CItpTcNAI"""
    defaultValue = 0


_CmlrRuleOrigImsiNai_Type.__name__ = "CItpTcNAI"
_CmlrRuleOrigImsiNai_Object = MibTableColumn
cmlrRuleOrigImsiNai = _CmlrRuleOrigImsiNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 45),
    _CmlrRuleOrigImsiNai_Type()
)
cmlrRuleOrigImsiNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigImsiNai.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigImsiNai.setDescription("The nature of specified address for the origination short message entity global title address specified within the message signal unit. This object only applies when the 'origImsiNai' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleOrigImsiNp_Type(CItpTcNumberingPlan):
    """Custom type cmlrRuleOrigImsiNp based on CItpTcNumberingPlan"""
    defaultValue = 0


_CmlrRuleOrigImsiNp_Type.__name__ = "CItpTcNumberingPlan"
_CmlrRuleOrigImsiNp_Object = MibTableColumn
cmlrRuleOrigImsiNp = _CmlrRuleOrigImsiNp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 46),
    _CmlrRuleOrigImsiNp_Type()
)
cmlrRuleOrigImsiNp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigImsiNp.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigImsiNp.setDescription("The numbering plan for the origination short message entity global title address specified within the message signal unit. This object only applies when the 'origImsiNp' bit is set in the cmlrRuleInputParameters object.")
_CmlrRuleOrigImsiMinDigits_Type = CmlrMinimumDigits
_CmlrRuleOrigImsiMinDigits_Object = MibTableColumn
cmlrRuleOrigImsiMinDigits = _CmlrRuleOrigImsiMinDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 47),
    _CmlrRuleOrigImsiMinDigits_Type()
)
cmlrRuleOrigImsiMinDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigImsiMinDigits.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigImsiMinDigits.setDescription("Specifies the minimum number of digits that the global title address specified by the cmlrRuleOrigImsiGta object can contain for rule to match. This object only applies when the 'origImsiMinDigits' bit is set in the cmlrRuleInputParameters object.")
_CmlrRuleOrigImsiMaxDigits_Type = CmlrMaximumDigits
_CmlrRuleOrigImsiMaxDigits_Object = MibTableColumn
cmlrRuleOrigImsiMaxDigits = _CmlrRuleOrigImsiMaxDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 48),
    _CmlrRuleOrigImsiMaxDigits_Type()
)
cmlrRuleOrigImsiMaxDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigImsiMaxDigits.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigImsiMaxDigits.setDescription("Specifies the maximum number of digits that the global title address specified by the cmlrRuleOrigImsiGta object can contain for rule to match. This object only applies when the 'origImsiMaxDigits' bit is set in the cmlrRuleInputParameters object.")


class _CmlrRuleOrigImsiTable_Type(CmlrName):
    """Custom type cmlrRuleOrigImsiTable based on CmlrName"""
    defaultHexValue = ""


_CmlrRuleOrigImsiTable_Type.__name__ = "CmlrName"
_CmlrRuleOrigImsiTable_Object = MibTableColumn
cmlrRuleOrigImsiTable = _CmlrRuleOrigImsiTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 49),
    _CmlrRuleOrigImsiTable_Type()
)
cmlrRuleOrigImsiTable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigImsiTable.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigImsiTable.setDescription("The name of the entry in the cmlrAddressTable that will be searched for matches. The table will be search for the following types of addresses based on values set in the cmlrRuleInputParameters object. This object only applies when the 'origImsiTable' bit is set in the cmlrRuleInputParameters object.")
_CmlrRuleOrigSmscMinDigits_Type = CmlrMinimumDigits
_CmlrRuleOrigSmscMinDigits_Object = MibTableColumn
cmlrRuleOrigSmscMinDigits = _CmlrRuleOrigSmscMinDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 50),
    _CmlrRuleOrigSmscMinDigits_Type()
)
cmlrRuleOrigSmscMinDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmscMinDigits.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmscMinDigits.setDescription("Specifies the minimum number of digits that the global title address specified by the cmlrRuleOrigSmscGta object can contain for rule to match. This object only applies when the 'origSmscMinDigits' bit is set in the cmlrRuleInputParameters object.")
_CmlrRuleOrigSmscMaxDigits_Type = CmlrMaximumDigits
_CmlrRuleOrigSmscMaxDigits_Object = MibTableColumn
cmlrRuleOrigSmscMaxDigits = _CmlrRuleOrigSmscMaxDigits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 6, 1, 51),
    _CmlrRuleOrigSmscMaxDigits_Type()
)
cmlrRuleOrigSmscMaxDigits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmscMaxDigits.setStatus("current")
if mibBuilder.loadTexts:
    cmlrRuleOrigSmscMaxDigits.setDescription("Specifies the maximum number of digits that the global title address specified by the cmlrRuleOrigSmscGta object can contain for rule to match. This object only applies when the 'origSmscMaxDigits' bit is set in the cmlrRuleInputParameters object.")
_CmlrResultSetTable_Object = MibTable
cmlrResultSetTable = _CmlrResultSetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 8)
)
if mibBuilder.loadTexts:
    cmlrResultSetTable.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultSetTable.setDescription("A table used to identify a group of results and define parameter that apply to all result within the group. Entries are added to this table via cmlrResultSetRowStatus object in accordance with the RowStatus convention.")
_CmlrResultSetTableEntry_Object = MibTableRow
cmlrResultSetTableEntry = _CmlrResultSetTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 8, 1)
)
cmlrResultSetTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrResultSetName"),
)
if mibBuilder.loadTexts:
    cmlrResultSetTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultSetTableEntry.setDescription("This table is used to define a collection of results.")
_CmlrResultSetName_Type = CmlrName
_CmlrResultSetName_Object = MibTableColumn
cmlrResultSetName = _CmlrResultSetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 8, 1, 1),
    _CmlrResultSetName_Type()
)
cmlrResultSetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmlrResultSetName.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultSetName.setDescription("A name used to define a result group.")


class _CmlrResultSetUnavailDiscard_Type(TruthValue):
    """Custom type cmlrResultSetUnavailDiscard based on TruthValue"""
    defaultValue = 1


_CmlrResultSetUnavailDiscard_Type.__name__ = "TruthValue"
_CmlrResultSetUnavailDiscard_Object = MibTableColumn
cmlrResultSetUnavailDiscard = _CmlrResultSetUnavailDiscard_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 8, 1, 2),
    _CmlrResultSetUnavailDiscard_Type()
)
cmlrResultSetUnavailDiscard.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrResultSetUnavailDiscard.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultSetUnavailDiscard.setDescription("When all results in a group are unavailable this object defines whether to discard packet or to return packet to SCCP layer for normal processing. 'true' Packet will be discarded. 'false' Packet will be returned to SCCP layer for normal processing.")
_CmlrResultSetRowStatus_Type = RowStatus
_CmlrResultSetRowStatus_Object = MibTableColumn
cmlrResultSetRowStatus = _CmlrResultSetRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 8, 1, 3),
    _CmlrResultSetRowStatus_Type()
)
cmlrResultSetRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrResultSetRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultSetRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cmlrResultSetTable following the RowStatus textual convention.")
_CmlrResultTable_Object = MibTable
cmlrResultTable = _CmlrResultTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 9)
)
if mibBuilder.loadTexts:
    cmlrResultTable.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultTable.setDescription("A table used to identify a group of destination resources The result group lists the appropriate destination resources, and the mechanism used to select a single destination for a given packet. State information is determined for each possible destination. Congested resources will only be used if no available, non-congested destinations exist. Only available destinations are considered for routing. Entries are added to this table via cmlrResultRowStatus object in accordance with the RowStatus convention.")
_CmlrResultTableEntry_Object = MibTableRow
cmlrResultTableEntry = _CmlrResultTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 9, 1)
)
cmlrResultTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrResultSetName"),
    (0, "CISCO-ITP-MLR-MIB", "cmlrResultNumber"),
)
if mibBuilder.loadTexts:
    cmlrResultTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultTableEntry.setDescription("This table is used to define a collection of multi-layer routing statements.")
_CmlrResultNumber_Type = CmlrId
_CmlrResultNumber_Object = MibTableColumn
cmlrResultNumber = _CmlrResultNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 9, 1, 1),
    _CmlrResultNumber_Type()
)
cmlrResultNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmlrResultNumber.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultNumber.setDescription("This object specifies the index for a list of results specified per result group. ")


class _CmlrResultType_Type(CmlrResultType):
    """Custom type cmlrResultType based on CmlrResultType"""
    defaultValue = 1


_CmlrResultType_Type.__name__ = "CmlrResultType"
_CmlrResultType_Object = MibTableColumn
cmlrResultType = _CmlrResultType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 9, 1, 2),
    _CmlrResultType_Type()
)
cmlrResultType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrResultType.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultType.setDescription("Result type used to route MSU.")
_CmlrResultNetwork_Type = CItpTcNetworkName
_CmlrResultNetwork_Object = MibTableColumn
cmlrResultNetwork = _CmlrResultNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 9, 1, 3),
    _CmlrResultNetwork_Type()
)
cmlrResultNetwork.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrResultNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultNetwork.setDescription("The network name is used to indicate the network in which the result parameters exist.")


class _CmlrResultOctet_Type(CmlrResultOctet):
    """Custom type cmlrResultOctet based on CmlrResultOctet"""
    defaultHexValue = ""


_CmlrResultOctet_Type.__name__ = "CmlrResultOctet"
_CmlrResultOctet_Object = MibTableColumn
cmlrResultOctet = _CmlrResultOctet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 9, 1, 4),
    _CmlrResultOctet_Type()
)
cmlrResultOctet.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrResultOctet.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultOctet.setDescription("Specified the information used to route the MSU based on cmlrResultType object.")


class _CmlrResultPc_Type(CItpTcPointCode):
    """Custom type cmlrResultPc based on CItpTcPointCode"""
    defaultValue = 0


_CmlrResultPc_Type.__name__ = "CItpTcPointCode"
_CmlrResultPc_Object = MibTableColumn
cmlrResultPc = _CmlrResultPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 9, 1, 5),
    _CmlrResultPc_Type()
)
cmlrResultPc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrResultPc.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultPc.setDescription("A destination point code that must exist in the MTP3 routing table, and its state is extracted from MTP3 for availability purposes. This object only has applies when the cmlrResultType has the 'pc' value. Otherwise, this object will return zero value.")


class _CmlrResultSsn_Type(CItpTcSubSystemNumber):
    """Custom type cmlrResultSsn based on CItpTcSubSystemNumber"""
    defaultValue = 0


_CmlrResultSsn_Type.__name__ = "CItpTcSubSystemNumber"
_CmlrResultSsn_Object = MibTableColumn
cmlrResultSsn = _CmlrResultSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 9, 1, 6),
    _CmlrResultSsn_Type()
)
cmlrResultSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrResultSsn.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultSsn.setDescription("The subsystem number to be inserted into MSU. This object only has applies when the cmlrResultType has the 'pcSsn' value. Otherwise, this object will return zero value.")


class _CmlrResultWeight_Type(Integer32):
    """Custom type cmlrResultWeight based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CmlrResultWeight_Type.__name__ = "Integer32"
_CmlrResultWeight_Object = MibTableColumn
cmlrResultWeight = _CmlrResultWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 9, 1, 7),
    _CmlrResultWeight_Type()
)
cmlrResultWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrResultWeight.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultWeight.setDescription("This object specifies the weight applied to the weighted round robin distribution algorithm used for multi-layer result group. An integer value in the range of 0 to 10. A value of ten indicates the resource should be selected ten times more than a resource assigned a weight of one.")
_CmlrResultCounts_Type = Counter32
_CmlrResultCounts_Object = MibTableColumn
cmlrResultCounts = _CmlrResultCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 9, 1, 8),
    _CmlrResultCounts_Type()
)
cmlrResultCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmlrResultCounts.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultCounts.setDescription("Number of times this entry was invoked.")
_CmlrResultRowStatus_Type = RowStatus
_CmlrResultRowStatus_Object = MibTableColumn
cmlrResultRowStatus = _CmlrResultRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 1, 9, 1, 9),
    _CmlrResultRowStatus_Type()
)
cmlrResultRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmlrResultRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmlrResultRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cmlrResultsTable following the RowStatus textual convention.")
_CiscoMlrMIBConform_ObjectIdentity = ObjectIdentity
ciscoMlrMIBConform = _CiscoMlrMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2)
)
_CiscoMlrMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoMlrMIBCompliances = _CiscoMlrMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 1)
)
_CiscoMlrMIBGroups_ObjectIdentity = ObjectIdentity
ciscoMlrMIBGroups = _CiscoMlrMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 2)
)

# Managed Objects groups

ciscoMlrTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 2, 1)
)
ciscoMlrTableGroup.setObjects(
      *(("CISCO-ITP-MLR-MIB", "cmlrTableLoadNotifEnabled"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstLastChanged"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstLastLoadTime"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstLoadStatus"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstLastURL"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstRoutedCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstAbortCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstContinueCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstSmsMoCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstSmsMtCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstSriSmCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstSmdPpCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstAlertScCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstSmsRequestCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstSmsNotifCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstUnsupSCCPmsgTypeCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstUnsupSegSCCPmsgCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstUnsupportedMsgCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstParsingErrorCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstNoResultCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstResultContinueCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstNoServerDiscardCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstResultGttCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstUnparsedCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstResultBlockCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstGTImismatchCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstAddrConvFailureCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstDestUnavailableCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstFailedTrigMatchCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstDiscontinuityTime"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstNoServerContinueCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstResultAsCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstResultPcCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstResultPcSsnCounts"))
)
if mibBuilder.loadTexts:
    ciscoMlrTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMlrTableGroup.setDescription("A collection of objects providing Mult-layer routing feature.")

ciscoMlrTriggerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 2, 2)
)
ciscoMlrTriggerGroup.setObjects(
      *(("CISCO-ITP-MLR-MIB", "cmlrTriggerParameters"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerGt"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerTransType"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerGti"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerPc"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerSsn"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerDpc"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerOpc"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerOpcMask"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerSi"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerNetwork"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerRuleset"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerActive"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerStartDateAndTime"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerEndDateAndTime"),
        ("CISCO-ITP-MLR-MIB", "cmlTriggerPreliminaryMatchCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerMatchCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrTriggerRowStatus"),
        ("CISCO-ITP-MLR-MIB", "cmlrSubTriggerParameters"),
        ("CISCO-ITP-MLR-MIB", "cmlrSubTriggerGt"),
        ("CISCO-ITP-MLR-MIB", "cmlrSubTriggerTransType"),
        ("CISCO-ITP-MLR-MIB", "cmlrSubTriggerGti"),
        ("CISCO-ITP-MLR-MIB", "cmlrSubTriggerNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrSubTriggerNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrSubTriggerPc"),
        ("CISCO-ITP-MLR-MIB", "cmlrSubTriggerSsn"),
        ("CISCO-ITP-MLR-MIB", "cmlrSubTriggerNetwork"),
        ("CISCO-ITP-MLR-MIB", "cmlrSubTriggerRuleset"),
        ("CISCO-ITP-MLR-MIB", "cmlrSubTriggerMatchCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrSubTriggerRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoMlrTriggerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMlrTriggerGroup.setDescription("A collection of objects related to Multi-layer triggers.")

ciscoMlrAddressGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 2, 3)
)
ciscoMlrAddressGroup.setObjects(
      *(("CISCO-ITP-MLR-MIB", "cmlrAddressResultParameters"),
        ("CISCO-ITP-MLR-MIB", "cmlrAddressResultNetwork"),
        ("CISCO-ITP-MLR-MIB", "cmlrAddressResultType"),
        ("CISCO-ITP-MLR-MIB", "cmlrAddressResultOctet"),
        ("CISCO-ITP-MLR-MIB", "cmlrAddressResultTransType"),
        ("CISCO-ITP-MLR-MIB", "cmlrAddressResultGti"),
        ("CISCO-ITP-MLR-MIB", "cmlrAddressResultNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrAddressResultNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrAddressResultPc"),
        ("CISCO-ITP-MLR-MIB", "cmlrAddressResultSsn"),
        ("CISCO-ITP-MLR-MIB", "cmlrAddressMatchCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrAddressRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoMlrAddressGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMlrAddressGroup.setDescription("A collection of objects related to Multi-layer Addresses.")

ciscoMlrRuleSetGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 2, 4)
)
ciscoMlrRuleSetGroup.setObjects(
      *(("CISCO-ITP-MLR-MIB", "cmlrRuleSetSegmented"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetProtocol"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetSearchType"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetStartDateAndTime"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetEndDateAndTime"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetRowStatus"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOperationType"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleProtocol"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleInputParameters"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestPort"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmscGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmscNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmscNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmscGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmscNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmscNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleProtocolId"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleTeleserviceId"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleAddressTable"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultParameters"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultNetwork"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultType"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultOctet"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultTransType"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultGti"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultPc"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultSsn"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleMatchCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoMlrRuleSetGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoMlrRuleSetGroup.setDescription("A collection of objects related to Multi-layer rule sets.")

ciscoMlrResultGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 2, 5)
)
ciscoMlrResultGroup.setObjects(
      *(("CISCO-ITP-MLR-MIB", "cmlrResultSetUnavailDiscard"),
        ("CISCO-ITP-MLR-MIB", "cmlrResultSetRowStatus"),
        ("CISCO-ITP-MLR-MIB", "cmlrResultNetwork"),
        ("CISCO-ITP-MLR-MIB", "cmlrResultType"),
        ("CISCO-ITP-MLR-MIB", "cmlrResultOctet"),
        ("CISCO-ITP-MLR-MIB", "cmlrResultPc"),
        ("CISCO-ITP-MLR-MIB", "cmlrResultSsn"),
        ("CISCO-ITP-MLR-MIB", "cmlrResultWeight"),
        ("CISCO-ITP-MLR-MIB", "cmlrResultCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrResultRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoMlrResultGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMlrResultGroup.setDescription("A collection of objects providing Multi-layer results feature.")

ciscoMlrRuleSetGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 2, 7)
)
ciscoMlrRuleSetGroupRev1.setObjects(
      *(("CISCO-ITP-MLR-MIB", "cmlrRuleSetSegmented"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetProtocol"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetSearchType"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetStartDateAndTime"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetEndDateAndTime"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetRowStatus"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOperationType"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleProtocol"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleInputParameters"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestPort"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmscGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmscNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmscNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmscGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmscNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmscNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleProtocolId"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleTeleserviceId"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleAddressTable"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultParameters"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultNetwork"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultType"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultOctet"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultTransType"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultGti"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultPc"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultSsn"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleMatchCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleRowStatus"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigAddressTable"))
)
if mibBuilder.loadTexts:
    ciscoMlrRuleSetGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoMlrRuleSetGroupRev1.setDescription("A collection of objects related to Multi-layer rule sets.")

ciscoMlrRuleSetGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 2, 8)
)
ciscoMlrRuleSetGroupRev2.setObjects(
      *(("CISCO-ITP-MLR-MIB", "cmlrRuleSetSegmented"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetProtocol"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetSearchType"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetStartDateAndTime"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetEndDateAndTime"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleSetRowStatus"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOperationType"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleProtocol"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleInputParameters"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestPort"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmscGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmscNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmscNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmscGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmscNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmscNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleProtocolId"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleTeleserviceId"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleAddressTable"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultParameters"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultNetwork"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultType"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultOctet"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultTransType"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultGti"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultPc"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleResultSsn"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleMatchCounts"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleRowStatus"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigAddressTable"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeMinDigits"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeMaxDigits"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeTableNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmeTableNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmscMinDigits"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleDestSmscMaxDigits"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeMinDigits"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeMaxDigits"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeTableNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmeTableNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigImsiGta"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigImsiNai"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigImsiNp"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigImsiMinDigits"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigImsiMaxDigits"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigImsiTable"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmscMinDigits"),
        ("CISCO-ITP-MLR-MIB", "cmlrRuleOrigSmscMaxDigits"))
)
if mibBuilder.loadTexts:
    ciscoMlrRuleSetGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMlrRuleSetGroupRev2.setDescription("A collection of objects related to Multi-layer rule sets.")


# Notification objects

ciscoMlrTableLoad = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 0, 1)
)
ciscoMlrTableLoad.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstLoadStatus"),
        ("CISCO-ITP-MLR-MIB", "cmlrInstLastURL"))
)
if mibBuilder.loadTexts:
    ciscoMlrTableLoad.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMlrTableLoad.setDescription("This notification is generated whenever a load operation is started or completed. Route table configurations can be loaded by CLI requests. In addition, route tables can loaded using configuration statements. This allows mlr tables to be reloaded whenever a device restarts.")


# Notifications groups

ciscoMlrNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 2, 6)
)
ciscoMlrNotificationsGroup.setObjects(
    ("CISCO-ITP-MLR-MIB", "ciscoMlrTableLoad")
)
if mibBuilder.loadTexts:
    ciscoMlrNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMlrNotificationsGroup.setDescription("Mult-layer routing notification objects.")


# Agent capabilities


# Module compliance

ciscoMlrMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 1, 1)
)
ciscoMlrMIBCompliance.setObjects(
      *(("CISCO-ITP-MLR-MIB", "ciscoMlrTableGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrTriggerGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrAddressGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrRuleSetGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrResultGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoMlrMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoMlrMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco CISCO-ITP-MLR-MIB")

ciscoMlrMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 1, 2)
)
ciscoMlrMIBComplianceRev1.setObjects(
      *(("CISCO-ITP-MLR-MIB", "ciscoMlrTableGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrTriggerGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrAddressGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrRuleSetGroupRev1"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrResultGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoMlrMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoMlrMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco CISCO-ITP-MLR-MIB")

ciscoMlrMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 396, 2, 1, 3)
)
ciscoMlrMIBComplianceRev2.setObjects(
      *(("CISCO-ITP-MLR-MIB", "ciscoMlrTableGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrTriggerGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrAddressGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrRuleSetGroupRev2"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrResultGroup"),
        ("CISCO-ITP-MLR-MIB", "ciscoMlrNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoMlrMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMlrMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco CISCO-ITP-MLR-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-MLR-MIB",
    **{"CmlrAddressDigits": CmlrAddressDigits,
       "CmlrAddressType": CmlrAddressType,
       "CmlrId": CmlrId,
       "CmlrName": CmlrName,
       "CmlrResultOctet": CmlrResultOctet,
       "CmlrResultParameters": CmlrResultParameters,
       "CmlrResultType": CmlrResultType,
       "CmlrRuleProtocol": CmlrRuleProtocol,
       "CmlrRuleSetName": CmlrRuleSetName,
       "CmlrMinimumDigits": CmlrMinimumDigits,
       "CmlrMaximumDigits": CmlrMaximumDigits,
       "ciscoMlrMIB": ciscoMlrMIB,
       "ciscoMlrMIBNotifs": ciscoMlrMIBNotifs,
       "ciscoMlrTableLoad": ciscoMlrTableLoad,
       "ciscoMlrMIBObjects": ciscoMlrMIBObjects,
       "cmlrScalars": cmlrScalars,
       "cmlrTableLoadNotifEnabled": cmlrTableLoadNotifEnabled,
       "cmlrInstTable": cmlrInstTable,
       "cmlrInstTableEntry": cmlrInstTableEntry,
       "cmlrInstLastChanged": cmlrInstLastChanged,
       "cmlrInstLastLoadTime": cmlrInstLastLoadTime,
       "cmlrInstLoadStatus": cmlrInstLoadStatus,
       "cmlrInstLastURL": cmlrInstLastURL,
       "cmlrInstRoutedCounts": cmlrInstRoutedCounts,
       "cmlrInstAbortCounts": cmlrInstAbortCounts,
       "cmlrInstContinueCounts": cmlrInstContinueCounts,
       "cmlrInstSmsMoCounts": cmlrInstSmsMoCounts,
       "cmlrInstSmsMtCounts": cmlrInstSmsMtCounts,
       "cmlrInstSriSmCounts": cmlrInstSriSmCounts,
       "cmlrInstSmdPpCounts": cmlrInstSmdPpCounts,
       "cmlrInstAlertScCounts": cmlrInstAlertScCounts,
       "cmlrInstSmsRequestCounts": cmlrInstSmsRequestCounts,
       "cmlrInstSmsNotifCounts": cmlrInstSmsNotifCounts,
       "cmlrInstUnsupSCCPmsgTypeCounts": cmlrInstUnsupSCCPmsgTypeCounts,
       "cmlrInstUnsupSegSCCPmsgCounts": cmlrInstUnsupSegSCCPmsgCounts,
       "cmlrInstUnsupportedMsgCounts": cmlrInstUnsupportedMsgCounts,
       "cmlrInstParsingErrorCounts": cmlrInstParsingErrorCounts,
       "cmlrInstNoResultCounts": cmlrInstNoResultCounts,
       "cmlrInstResultContinueCounts": cmlrInstResultContinueCounts,
       "cmlrInstNoServerDiscardCounts": cmlrInstNoServerDiscardCounts,
       "cmlrInstResultGttCounts": cmlrInstResultGttCounts,
       "cmlrInstUnparsedCounts": cmlrInstUnparsedCounts,
       "cmlrInstResultBlockCounts": cmlrInstResultBlockCounts,
       "cmlrInstGTImismatchCounts": cmlrInstGTImismatchCounts,
       "cmlrInstAddrConvFailureCounts": cmlrInstAddrConvFailureCounts,
       "cmlrInstDestUnavailableCounts": cmlrInstDestUnavailableCounts,
       "cmlrInstFailedTrigMatchCounts": cmlrInstFailedTrigMatchCounts,
       "cmlrInstDiscontinuityTime": cmlrInstDiscontinuityTime,
       "cmlrInstNoServerContinueCounts": cmlrInstNoServerContinueCounts,
       "cmlrInstResultAsCounts": cmlrInstResultAsCounts,
       "cmlrInstResultPcCounts": cmlrInstResultPcCounts,
       "cmlrInstResultPcSsnCounts": cmlrInstResultPcSsnCounts,
       "cmlrTriggerTable": cmlrTriggerTable,
       "cmlrTriggerTableEntry": cmlrTriggerTableEntry,
       "cmlrTableName": cmlrTableName,
       "cmlrTriggerNumber": cmlrTriggerNumber,
       "cmlrTriggerParameters": cmlrTriggerParameters,
       "cmlrTriggerGt": cmlrTriggerGt,
       "cmlrTriggerTransType": cmlrTriggerTransType,
       "cmlrTriggerGti": cmlrTriggerGti,
       "cmlrTriggerNp": cmlrTriggerNp,
       "cmlrTriggerNai": cmlrTriggerNai,
       "cmlrTriggerPc": cmlrTriggerPc,
       "cmlrTriggerSsn": cmlrTriggerSsn,
       "cmlrTriggerDpc": cmlrTriggerDpc,
       "cmlrTriggerOpc": cmlrTriggerOpc,
       "cmlrTriggerOpcMask": cmlrTriggerOpcMask,
       "cmlrTriggerSi": cmlrTriggerSi,
       "cmlrTriggerNetwork": cmlrTriggerNetwork,
       "cmlrTriggerRuleset": cmlrTriggerRuleset,
       "cmlrTriggerActive": cmlrTriggerActive,
       "cmlrTriggerStartDateAndTime": cmlrTriggerStartDateAndTime,
       "cmlrTriggerEndDateAndTime": cmlrTriggerEndDateAndTime,
       "cmlTriggerPreliminaryMatchCounts": cmlTriggerPreliminaryMatchCounts,
       "cmlrTriggerMatchCounts": cmlrTriggerMatchCounts,
       "cmlrTriggerRowStatus": cmlrTriggerRowStatus,
       "cmlrSubTriggerTable": cmlrSubTriggerTable,
       "cmlrSubTriggerTableEntry": cmlrSubTriggerTableEntry,
       "cmlrSubTriggerNumber": cmlrSubTriggerNumber,
       "cmlrSubTriggerParameters": cmlrSubTriggerParameters,
       "cmlrSubTriggerGt": cmlrSubTriggerGt,
       "cmlrSubTriggerTransType": cmlrSubTriggerTransType,
       "cmlrSubTriggerGti": cmlrSubTriggerGti,
       "cmlrSubTriggerNp": cmlrSubTriggerNp,
       "cmlrSubTriggerNai": cmlrSubTriggerNai,
       "cmlrSubTriggerPc": cmlrSubTriggerPc,
       "cmlrSubTriggerSsn": cmlrSubTriggerSsn,
       "cmlrSubTriggerNetwork": cmlrSubTriggerNetwork,
       "cmlrSubTriggerRuleset": cmlrSubTriggerRuleset,
       "cmlrSubTriggerMatchCounts": cmlrSubTriggerMatchCounts,
       "cmlrSubTriggerRowStatus": cmlrSubTriggerRowStatus,
       "cmlrAddressTable": cmlrAddressTable,
       "cmlrAddressTableEntry": cmlrAddressTableEntry,
       "cmlrAddressTableName": cmlrAddressTableName,
       "cmlrAddressType": cmlrAddressType,
       "cmlrAddressDigits": cmlrAddressDigits,
       "cmlrAddressExactMatch": cmlrAddressExactMatch,
       "cmlrAddressResultParameters": cmlrAddressResultParameters,
       "cmlrAddressResultNetwork": cmlrAddressResultNetwork,
       "cmlrAddressResultType": cmlrAddressResultType,
       "cmlrAddressResultOctet": cmlrAddressResultOctet,
       "cmlrAddressResultTransType": cmlrAddressResultTransType,
       "cmlrAddressResultGti": cmlrAddressResultGti,
       "cmlrAddressResultNp": cmlrAddressResultNp,
       "cmlrAddressResultNai": cmlrAddressResultNai,
       "cmlrAddressResultPc": cmlrAddressResultPc,
       "cmlrAddressResultSsn": cmlrAddressResultSsn,
       "cmlrAddressMatchCounts": cmlrAddressMatchCounts,
       "cmlrAddressRowStatus": cmlrAddressRowStatus,
       "cmlrRuleSetTable": cmlrRuleSetTable,
       "cmlrRuleSetTableEntry": cmlrRuleSetTableEntry,
       "cmlrRuleSetName": cmlrRuleSetName,
       "cmlrRuleSetSegmented": cmlrRuleSetSegmented,
       "cmlrRuleSetProtocol": cmlrRuleSetProtocol,
       "cmlrRuleSetSearchType": cmlrRuleSetSearchType,
       "cmlrRuleSetStartDateAndTime": cmlrRuleSetStartDateAndTime,
       "cmlrRuleSetEndDateAndTime": cmlrRuleSetEndDateAndTime,
       "cmlrRuleSetRowStatus": cmlrRuleSetRowStatus,
       "cmlrRuleTable": cmlrRuleTable,
       "cmlrRuleTableEntry": cmlrRuleTableEntry,
       "cmlrRuleNumber": cmlrRuleNumber,
       "cmlrRuleOperationType": cmlrRuleOperationType,
       "cmlrRuleProtocol": cmlrRuleProtocol,
       "cmlrRuleInputParameters": cmlrRuleInputParameters,
       "cmlrRuleDestPort": cmlrRuleDestPort,
       "cmlrRuleDestSmeGta": cmlrRuleDestSmeGta,
       "cmlrRuleDestSmeNai": cmlrRuleDestSmeNai,
       "cmlrRuleDestSmeNp": cmlrRuleDestSmeNp,
       "cmlrRuleDestSmscGta": cmlrRuleDestSmscGta,
       "cmlrRuleDestSmscNai": cmlrRuleDestSmscNai,
       "cmlrRuleDestSmscNp": cmlrRuleDestSmscNp,
       "cmlrRuleOrigSmeGta": cmlrRuleOrigSmeGta,
       "cmlrRuleOrigSmeNai": cmlrRuleOrigSmeNai,
       "cmlrRuleOrigSmeNp": cmlrRuleOrigSmeNp,
       "cmlrRuleOrigSmscGta": cmlrRuleOrigSmscGta,
       "cmlrRuleOrigSmscNai": cmlrRuleOrigSmscNai,
       "cmlrRuleOrigSmscNp": cmlrRuleOrigSmscNp,
       "cmlrRuleProtocolId": cmlrRuleProtocolId,
       "cmlrRuleTeleserviceId": cmlrRuleTeleserviceId,
       "cmlrRuleAddressTable": cmlrRuleAddressTable,
       "cmlrRuleResultParameters": cmlrRuleResultParameters,
       "cmlrRuleResultNetwork": cmlrRuleResultNetwork,
       "cmlrRuleResultType": cmlrRuleResultType,
       "cmlrRuleResultOctet": cmlrRuleResultOctet,
       "cmlrRuleResultTransType": cmlrRuleResultTransType,
       "cmlrRuleResultGti": cmlrRuleResultGti,
       "cmlrRuleResultNp": cmlrRuleResultNp,
       "cmlrRuleResultNai": cmlrRuleResultNai,
       "cmlrRuleResultPc": cmlrRuleResultPc,
       "cmlrRuleResultSsn": cmlrRuleResultSsn,
       "cmlrRuleMatchCounts": cmlrRuleMatchCounts,
       "cmlrRuleRowStatus": cmlrRuleRowStatus,
       "cmlrRuleOrigAddressTable": cmlrRuleOrigAddressTable,
       "cmlrRuleDestSmeMinDigits": cmlrRuleDestSmeMinDigits,
       "cmlrRuleDestSmeMaxDigits": cmlrRuleDestSmeMaxDigits,
       "cmlrRuleDestSmeTableNai": cmlrRuleDestSmeTableNai,
       "cmlrRuleDestSmeTableNp": cmlrRuleDestSmeTableNp,
       "cmlrRuleDestSmscMinDigits": cmlrRuleDestSmscMinDigits,
       "cmlrRuleDestSmscMaxDigits": cmlrRuleDestSmscMaxDigits,
       "cmlrRuleOrigSmeMinDigits": cmlrRuleOrigSmeMinDigits,
       "cmlrRuleOrigSmeMaxDigits": cmlrRuleOrigSmeMaxDigits,
       "cmlrRuleOrigSmeTableNai": cmlrRuleOrigSmeTableNai,
       "cmlrRuleOrigSmeTableNp": cmlrRuleOrigSmeTableNp,
       "cmlrRuleOrigImsiGta": cmlrRuleOrigImsiGta,
       "cmlrRuleOrigImsiNai": cmlrRuleOrigImsiNai,
       "cmlrRuleOrigImsiNp": cmlrRuleOrigImsiNp,
       "cmlrRuleOrigImsiMinDigits": cmlrRuleOrigImsiMinDigits,
       "cmlrRuleOrigImsiMaxDigits": cmlrRuleOrigImsiMaxDigits,
       "cmlrRuleOrigImsiTable": cmlrRuleOrigImsiTable,
       "cmlrRuleOrigSmscMinDigits": cmlrRuleOrigSmscMinDigits,
       "cmlrRuleOrigSmscMaxDigits": cmlrRuleOrigSmscMaxDigits,
       "cmlrResultSetTable": cmlrResultSetTable,
       "cmlrResultSetTableEntry": cmlrResultSetTableEntry,
       "cmlrResultSetName": cmlrResultSetName,
       "cmlrResultSetUnavailDiscard": cmlrResultSetUnavailDiscard,
       "cmlrResultSetRowStatus": cmlrResultSetRowStatus,
       "cmlrResultTable": cmlrResultTable,
       "cmlrResultTableEntry": cmlrResultTableEntry,
       "cmlrResultNumber": cmlrResultNumber,
       "cmlrResultType": cmlrResultType,
       "cmlrResultNetwork": cmlrResultNetwork,
       "cmlrResultOctet": cmlrResultOctet,
       "cmlrResultPc": cmlrResultPc,
       "cmlrResultSsn": cmlrResultSsn,
       "cmlrResultWeight": cmlrResultWeight,
       "cmlrResultCounts": cmlrResultCounts,
       "cmlrResultRowStatus": cmlrResultRowStatus,
       "ciscoMlrMIBConform": ciscoMlrMIBConform,
       "ciscoMlrMIBCompliances": ciscoMlrMIBCompliances,
       "ciscoMlrMIBCompliance": ciscoMlrMIBCompliance,
       "ciscoMlrMIBComplianceRev1": ciscoMlrMIBComplianceRev1,
       "ciscoMlrMIBComplianceRev2": ciscoMlrMIBComplianceRev2,
       "ciscoMlrMIBGroups": ciscoMlrMIBGroups,
       "ciscoMlrTableGroup": ciscoMlrTableGroup,
       "ciscoMlrTriggerGroup": ciscoMlrTriggerGroup,
       "ciscoMlrAddressGroup": ciscoMlrAddressGroup,
       "ciscoMlrRuleSetGroup": ciscoMlrRuleSetGroup,
       "ciscoMlrResultGroup": ciscoMlrResultGroup,
       "ciscoMlrNotificationsGroup": ciscoMlrNotificationsGroup,
       "ciscoMlrRuleSetGroupRev1": ciscoMlrRuleSetGroupRev1,
       "ciscoMlrRuleSetGroupRev2": ciscoMlrRuleSetGroupRev2}
)
