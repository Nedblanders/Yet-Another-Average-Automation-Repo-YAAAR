# SNMP MIB module (CISCO-AON-STATUS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-AON-STATUS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:32 2026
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

(CiscoPort,
 CiscoURLString) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoPort",
    "CiscoURLString")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoAonStatusMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 646)
)
if mibBuilder.loadTexts:
    ciscoAonStatusMIB.setRevisions(
        ("2008-03-06 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAonStatusMIB.setLastUpdated("200803060000Z")
if mibBuilder.loadTexts:
    ciscoAonStatusMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAonStatusMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-aon@cisco.com")
if mibBuilder.loadTexts:
    ciscoAonStatusMIB.setDescription("This MIB module defines managed objects that facilitate the management of AON node. The information available through this MIB includes o AON node state i.e., whether the AON node is 'unregistered', 'registered', 'active', 'inactive'. o Node metrics information when a node is in the 'active' state. o The node metrics information includes the number of messages received by the node, number of PEPs deployed and number of messages received by a PEP as well as information about the end points that the messages are delivered to. The metrics are reset when the AON data plane is restarted. The following terms are used throughout this MIB: AON : Application Oriented Networking. _____________ | AON | | Management | | Console | |____________| | | | | ____ |____________________________ | | AON Node | | __V_________ _________ | | | | | | | | | AON | | AON | | | | Management|---->| Data | | | | Agent | | Plane | | | |___________ |________| | | | |_________________________________| Figure 1 : AON AON data plane: This is the piece of software that runs on the AON node and is responsible for processing application message traffic. AMC : AON Management Console. A Web-based application used to manage the AON installation, upgrade, and operation. This is also referred to as the AON Management Plane. AMA : AON Management Agent. An agent that runs on the AON node and acts as intermediary between the AON data plane and the AMC. AON Node : An AON node is either a single device (blade or appliance) or a virtual cluster of devices (blades or appliances) that are running the AON software. AON Cloud : A group of AON nodes that are connected together via NextHop configuration is referred to as an AON cloud. _____________ _____________ | Source | | Destination | | End point | | End point | | Application | | Application | | ____________| |_____________| _____|________________________________^_____ ( | AON Cloud | ) ( __V______ ________ ____|___ ) ( | | | | | | ) ( | AON | | AON | | AON | ) ( | Entry | | Inter- | | Exit | ) ( | Node | | mediate| | Node | ) ( | |---->| Node |---->| | ) ( | | | | | | ) ( | | | | | | ) ( |_______ | |_______ | |________| ) ( ) ( ) (___________________________________________ ) Figure 2: AON Cloud Entry Node : The first node in an AON cloud, generally the one closest to the client, is known as the Entry Node. This node is also sometimes referred to as the Client Proxy. Exit Node : The ultimate node in an AON cloud, generally the one closest to the server, is known as the Exit Node. This node is also sometimes referred to as the Server Proxy. Intermediate Node : Any AON node in an AON cloud that is neither directly communicating with the client or the server (i.e. neither an Entry Node nor an Exit Node) is known as an Intermediate Node. PEP : Policy Execution Plan. A PEP is a sequence of bladelets that determine how a message is processed in AON. MEP : Message Exchange Pattern. MEP describes the pattern of messages required by a communications protocol to establish or use a communication channel. There are two major message exchange patterns: a request response pattern, and a one way pattern. Bladelet : A bladelet is a piece of software that performs a specific message handling function. Bladelets are combined together into PEPs. Send Bladelet : Routing bladelet that sends a message to a selected destination. Notify Bladelet : Bladelet for generating a custom notification (either as SNMP trap or email) based on user specified condition. NamedException : A NamedException is exposed by a bladelet as connection points to identify a recoverable exception. The action to handle a NamedException thrown by a bladelet can be explicitly designed in the PEP by associating a execution path which comprises of a series of bladelet. Exception Block : It is the block in the PEP that is marked by the exception marker and which is executed in case of a bladelet exception that is not a NamedException that has an output path associated with it. URI : Uniform Resource Identifier. A URI (Uniform Resource Identifier) is the way you identify any content in the Internet space, whether it be a page of text, a video or sound clip, a still or animated image, or a program. The most common form of URI is the Web page address, which is a particular form or subset of URI called a Uniform Resource Locator (URL). A URI typically describes: * mechanism used to access the resource * specific computer that the resource is housed in * specific name of the resource (a file name) on the computer. URL : Uniform Resource Locator. A URL (Uniform Resource Locator) is the unique Internet address for a file. The URL contains the name of the protocol to be used to access the file resource, a domain name that identifies a specific computer on the Internet, and a pathname, a hierarchical description that specifies the location of a file in that computer. End point: An end point is an application that is either a sender (client) or a receiver (server) of messages that communicates with AON.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoAonStatusMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoAonStatusMIBNotifs = _CiscoAonStatusMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 0)
)
_CiscoAonStatusMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAonStatusMIBObjects = _CiscoAonStatusMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1)
)
_CaonSystemInfo_ObjectIdentity = ObjectIdentity
caonSystemInfo = _CaonSystemInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1)
)


class _CaonNodeState_Type(Integer32):
    """Custom type caonNodeState based on Integer32"""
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
        *(("unregistered", 1),
          ("registered", 2),
          ("active", 3),
          ("inactive", 4))
    )


_CaonNodeState_Type.__name__ = "Integer32"
_CaonNodeState_Object = MibScalar
caonNodeState = _CaonNodeState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 1),
    _CaonNodeState_Type()
)
caonNodeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonNodeState.setStatus("current")
if mibBuilder.loadTexts:
    caonNodeState.setDescription("This object indicates the node state. 'unregistered': Node is not yet registered with AMC. 'registered' : Node has registered with AMC but is not yet activated. 'active' : Node has been activated from AMC and is ready to process messages. 'inactive' : Node has been activated from AMC but AON process is down.")
_CaonBootTime_Type = TimeStamp
_CaonBootTime_Object = MibScalar
caonBootTime = _CaonBootTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 2),
    _CaonBootTime_Type()
)
caonBootTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonBootTime.setStatus("current")
if mibBuilder.loadTexts:
    caonBootTime.setDescription("This object indicates the value of sysUpTime when the AON data plane was bootstrapped successfully.")
_CaonLastActivateTime_Type = DateAndTime
_CaonLastActivateTime_Object = MibScalar
caonLastActivateTime = _CaonLastActivateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 3),
    _CaonLastActivateTime_Type()
)
caonLastActivateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonLastActivateTime.setStatus("current")
if mibBuilder.loadTexts:
    caonLastActivateTime.setDescription("This object indicates the local time at the node when the node was last activated from AMC.")
_CaonReceivedMessages_Type = Counter32
_CaonReceivedMessages_Object = MibScalar
caonReceivedMessages = _CaonReceivedMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 4),
    _CaonReceivedMessages_Type()
)
caonReceivedMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonReceivedMessages.setStatus("current")
if mibBuilder.loadTexts:
    caonReceivedMessages.setUnits("messages")
if mibBuilder.loadTexts:
    caonReceivedMessages.setDescription("This object indicates the aggregate count of messages received by the node. This includes all the messages for which a PEP was executed as well as the messages that were pass-through and did not involve any PEP invocation. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of caonCounterDiscontinuityTime object.")
_CaonAmcIpAddressType_Type = InetAddressType
_CaonAmcIpAddressType_Object = MibScalar
caonAmcIpAddressType = _CaonAmcIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 5),
    _CaonAmcIpAddressType_Type()
)
caonAmcIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonAmcIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    caonAmcIpAddressType.setDescription("This object indicates the type of IP address by which the AMC for the node is reachable.")
_CaonAmcIpAddress_Type = InetAddress
_CaonAmcIpAddress_Object = MibScalar
caonAmcIpAddress = _CaonAmcIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 6),
    _CaonAmcIpAddress_Type()
)
caonAmcIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonAmcIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    caonAmcIpAddress.setDescription("This object indicates the IP Address of the AMC managing this node. The type of this address is determined by the value of caonAmcIpAddressType object")
_CaonPepCount_Type = Gauge32
_CaonPepCount_Object = MibScalar
caonPepCount = _CaonPepCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 7),
    _CaonPepCount_Type()
)
caonPepCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonPepCount.setStatus("current")
if mibBuilder.loadTexts:
    caonPepCount.setUnits("PEPs")
if mibBuilder.loadTexts:
    caonPepCount.setDescription("This object indicates the total number of PEPs that are deployed on the node.")
_CaonPepTable_Object = MibTable
caonPepTable = _CaonPepTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 8)
)
if mibBuilder.loadTexts:
    caonPepTable.setStatus("current")
if mibBuilder.loadTexts:
    caonPepTable.setDescription("This table lists descriptive and status information about the PEPs contained by this AON node.")
_CaonPepEntry_Object = MibTableRow
caonPepEntry = _CaonPepEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 8, 1)
)
caonPepEntry.setIndexNames(
    (0, "CISCO-AON-STATUS-MIB", "caonPepIndex"),
)
if mibBuilder.loadTexts:
    caonPepEntry.setStatus("current")
if mibBuilder.loadTexts:
    caonPepEntry.setDescription("The entry in caonPepTable containing information about a single PEP. When AON data plane bootstraps, an entry is created for each PEP that has been deployed on the AON node. When PEPs are deployed from AMC to AON node after AON data plane bootstraps, an entry for each PEP is added to the table. An entry is deleted from the table when the PEP is deleted from AMC.")


class _CaonPepIndex_Type(Unsigned32):
    """Custom type caonPepIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CaonPepIndex_Type.__name__ = "Unsigned32"
_CaonPepIndex_Object = MibTableColumn
caonPepIndex = _CaonPepIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 8, 1, 1),
    _CaonPepIndex_Type()
)
caonPepIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caonPepIndex.setStatus("current")
if mibBuilder.loadTexts:
    caonPepIndex.setDescription("This object indicates an arbitary integer value that uniquely identifies a PEP.")


class _CaonPepName_Type(SnmpAdminString):
    """Custom type caonPepName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CaonPepName_Type.__name__ = "SnmpAdminString"
_CaonPepName_Object = MibTableColumn
caonPepName = _CaonPepName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 8, 1, 2),
    _CaonPepName_Type()
)
caonPepName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonPepName.setStatus("current")
if mibBuilder.loadTexts:
    caonPepName.setDescription("This object indicates the name of the PEP.")


class _CaonPepStyle_Type(Integer32):
    """Custom type caonPepStyle based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("oneWay", 1),
          ("requestResponse", 2))
    )


_CaonPepStyle_Type.__name__ = "Integer32"
_CaonPepStyle_Object = MibTableColumn
caonPepStyle = _CaonPepStyle_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 8, 1, 3),
    _CaonPepStyle_Type()
)
caonPepStyle.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonPepStyle.setStatus("current")
if mibBuilder.loadTexts:
    caonPepStyle.setDescription("This object indicates the PEP interaction style commonly known as the MEP. The possible values are: 'oneWay' : Response is not expected from the receiving end point. AON does not wait for response message in this case. 'requestResponse' : Response is expected from the receiving end point. AON waits for the response from the receiving end point. However, the PEP interaction style can be overridden by the Send Bladelet interaction style. If the user specifies the interaction style to be 'oneWay' in the Send bladelet, it overrides the PEP level interaction style and AON does not wait for a response from the receiving end point.")
_CaonPepReceivedMessages_Type = Counter32
_CaonPepReceivedMessages_Object = MibTableColumn
caonPepReceivedMessages = _CaonPepReceivedMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 8, 1, 4),
    _CaonPepReceivedMessages_Type()
)
caonPepReceivedMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonPepReceivedMessages.setStatus("current")
if mibBuilder.loadTexts:
    caonPepReceivedMessages.setDescription("This object indicates the total number of messages that were received and for which this PEP was executed. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of caonCounterDiscontinuityTime object.")
_CaonPepFailures_Type = Counter32
_CaonPepFailures_Object = MibTableColumn
caonPepFailures = _CaonPepFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 8, 1, 5),
    _CaonPepFailures_Type()
)
caonPepFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonPepFailures.setStatus("current")
if mibBuilder.loadTexts:
    caonPepFailures.setDescription("This object indicates the number of times the PEP execution failed and PEP was forced to execute the exception path. This count is incremented whether an exception path is present or not. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of caonCounterDiscontinuityTime object.")
_CaonPepSecurityFailures_Type = Counter32
_CaonPepSecurityFailures_Object = MibTableColumn
caonPepSecurityFailures = _CaonPepSecurityFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 8, 1, 6),
    _CaonPepSecurityFailures_Type()
)
caonPepSecurityFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonPepSecurityFailures.setStatus("current")
if mibBuilder.loadTexts:
    caonPepSecurityFailures.setDescription("This object indicates the number of times authentication and certificate validation failures were encountered during PEP execution. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of caonCounterDiscontinuityTime object.")
_CaonPepEndPointTable_Object = MibTable
caonPepEndPointTable = _CaonPepEndPointTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 10)
)
if mibBuilder.loadTexts:
    caonPepEndPointTable.setStatus("current")
if mibBuilder.loadTexts:
    caonPepEndPointTable.setDescription("This table lists the end points that the messages were delivered to during PEP execution.")
_CaonPepEndPointEntry_Object = MibTableRow
caonPepEndPointEntry = _CaonPepEndPointEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 10, 1)
)
caonPepEndPointEntry.setIndexNames(
    (0, "CISCO-AON-STATUS-MIB", "caonPepIndex"),
    (0, "CISCO-AON-STATUS-MIB", "caonPepEndPointIndex"),
)
if mibBuilder.loadTexts:
    caonPepEndPointEntry.setStatus("current")
if mibBuilder.loadTexts:
    caonPepEndPointEntry.setDescription("Each entry contains information about an end point that the messages were delivered to during PEP execution. An entry is added to the table when a message is delivered to the end point for the first time during PEP execution. An entry is deleted from this table if the corresponding PEP is deleted from AMC.")


class _CaonPepEndPointIndex_Type(Unsigned32):
    """Custom type caonPepEndPointIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CaonPepEndPointIndex_Type.__name__ = "Unsigned32"
_CaonPepEndPointIndex_Object = MibTableColumn
caonPepEndPointIndex = _CaonPepEndPointIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 10, 1, 1),
    _CaonPepEndPointIndex_Type()
)
caonPepEndPointIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caonPepEndPointIndex.setStatus("current")
if mibBuilder.loadTexts:
    caonPepEndPointIndex.setDescription("This object indicates an arbitary integer-value that uniquely identifies the PEP end point.")
_CaonPepEndPointUrl_Type = CiscoURLString
_CaonPepEndPointUrl_Object = MibTableColumn
caonPepEndPointUrl = _CaonPepEndPointUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 10, 1, 2),
    _CaonPepEndPointUrl_Type()
)
caonPepEndPointUrl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonPepEndPointUrl.setStatus("current")
if mibBuilder.loadTexts:
    caonPepEndPointUrl.setDescription("This object indicates the URL of the end point. This URL does not include the query parameters.")
_CaonEndPointAttemptedMessages_Type = Counter32
_CaonEndPointAttemptedMessages_Object = MibTableColumn
caonEndPointAttemptedMessages = _CaonEndPointAttemptedMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 10, 1, 3),
    _CaonEndPointAttemptedMessages_Type()
)
caonEndPointAttemptedMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonEndPointAttemptedMessages.setStatus("current")
if mibBuilder.loadTexts:
    caonEndPointAttemptedMessages.setDescription("This object indicates the number of message delivery attempts to the end point. For example, if a message was delivered successfully on the initial try this counter will be incremented by 1; however, if that message was not successfully delivered on the initial try and 3 retry attempts were made, then the counter will be incremented by 4. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of caonCounterDiscontinuityTime object.")
_CaonOneWayDeliveredMessages_Type = Counter32
_CaonOneWayDeliveredMessages_Object = MibTableColumn
caonOneWayDeliveredMessages = _CaonOneWayDeliveredMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 10, 1, 4),
    _CaonOneWayDeliveredMessages_Type()
)
caonOneWayDeliveredMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonOneWayDeliveredMessages.setStatus("current")
if mibBuilder.loadTexts:
    caonOneWayDeliveredMessages.setDescription("This object indicates the number of one-way messages successfully delivered to the end point. This count includes only those messages that do not require a response from the end point. However in case the AON node is not the exit node but rather an entry or intermediate node hop in the AON cloud then this counter represents successful delivery to the next hop. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of caonCounterDiscontinuityTime object.")
_CaonOneWayFailedMessages_Type = Counter32
_CaonOneWayFailedMessages_Object = MibTableColumn
caonOneWayFailedMessages = _CaonOneWayFailedMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 10, 1, 5),
    _CaonOneWayFailedMessages_Type()
)
caonOneWayFailedMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonOneWayFailedMessages.setStatus("current")
if mibBuilder.loadTexts:
    caonOneWayFailedMessages.setDescription("This object indicates the number of one-way messages that failed delivery to the end point. This count includes only those messages that do not require a response from the end point. However in case the AON node is not the exit node but rather an entry or intermediate node hop in the AON cloud then this counter represents failed delivery to the next hop. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of caonCounterDiscontinuityTime object.")
_CaonReqResponseDeliveredMessages_Type = Counter32
_CaonReqResponseDeliveredMessages_Object = MibTableColumn
caonReqResponseDeliveredMessages = _CaonReqResponseDeliveredMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 10, 1, 6),
    _CaonReqResponseDeliveredMessages_Type()
)
caonReqResponseDeliveredMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonReqResponseDeliveredMessages.setStatus("current")
if mibBuilder.loadTexts:
    caonReqResponseDeliveredMessages.setUnits("messages")
if mibBuilder.loadTexts:
    caonReqResponseDeliveredMessages.setDescription("This object indicates the number of response required messages successfully delivered to the end point. The count includes only those messages for which a response was received successfully from the end point. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of caonCounterDiscontinuityTime object.")
_CaonReqResponseFailedMessages_Type = Counter32
_CaonReqResponseFailedMessages_Object = MibTableColumn
caonReqResponseFailedMessages = _CaonReqResponseFailedMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 10, 1, 7),
    _CaonReqResponseFailedMessages_Type()
)
caonReqResponseFailedMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonReqResponseFailedMessages.setStatus("current")
if mibBuilder.loadTexts:
    caonReqResponseFailedMessages.setUnits("messages")
if mibBuilder.loadTexts:
    caonReqResponseFailedMessages.setDescription("This object indicates the number of response required messages that failed delivery to the end point. This count includes only those messages for which a response message was expected from the end point. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of caonCounterDiscontinuityTime object.")
_CaonEndPointMinResponseTime_Type = TimeTicks
_CaonEndPointMinResponseTime_Object = MibTableColumn
caonEndPointMinResponseTime = _CaonEndPointMinResponseTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 10, 1, 8),
    _CaonEndPointMinResponseTime_Type()
)
caonEndPointMinResponseTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonEndPointMinResponseTime.setStatus("current")
if mibBuilder.loadTexts:
    caonEndPointMinResponseTime.setDescription("This object indicates the minimum response time experienced by the PEP to receive a response from the end point.")
_CaonEndPointMaxResponseTime_Type = TimeTicks
_CaonEndPointMaxResponseTime_Object = MibTableColumn
caonEndPointMaxResponseTime = _CaonEndPointMaxResponseTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 10, 1, 9),
    _CaonEndPointMaxResponseTime_Type()
)
caonEndPointMaxResponseTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonEndPointMaxResponseTime.setStatus("current")
if mibBuilder.loadTexts:
    caonEndPointMaxResponseTime.setDescription("This object indicates the maximum response time experienced by the PEP to receive a response from the end point.")
_CaonEndPointAvgResponseTime_Type = TimeTicks
_CaonEndPointAvgResponseTime_Object = MibTableColumn
caonEndPointAvgResponseTime = _CaonEndPointAvgResponseTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 10, 1, 10),
    _CaonEndPointAvgResponseTime_Type()
)
caonEndPointAvgResponseTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonEndPointAvgResponseTime.setStatus("current")
if mibBuilder.loadTexts:
    caonEndPointAvgResponseTime.setDescription("This object indicates the average response time experienced by the PEP to receive a response from the end point.")
_CaonCounterDiscontinuityTime_Type = TimeStamp
_CaonCounterDiscontinuityTime_Object = MibScalar
caonCounterDiscontinuityTime = _CaonCounterDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 1, 11),
    _CaonCounterDiscontinuityTime_Type()
)
caonCounterDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caonCounterDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    caonCounterDiscontinuityTime.setDescription("The value of sysUpTime at the most recent occasion at which one or more of the counters suffered a discontinuity. The relevant counters are the specific instances associated with any Counter32 or Counter64 object in the MIB. If no such discontinuities have occured since the last initialization of the local management subsystem, then this object contains a zero value.")
_CaonNotificationInfo_ObjectIdentity = ObjectIdentity
caonNotificationInfo = _CaonNotificationInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 2)
)


class _CaonMessageSrcUri_Type(SnmpAdminString):
    """Custom type caonMessageSrcUri based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CaonMessageSrcUri_Type.__name__ = "SnmpAdminString"
_CaonMessageSrcUri_Object = MibScalar
caonMessageSrcUri = _CaonMessageSrcUri_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 2, 1),
    _CaonMessageSrcUri_Type()
)
caonMessageSrcUri.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    caonMessageSrcUri.setStatus("current")
if mibBuilder.loadTexts:
    caonMessageSrcUri.setDescription("This object indicates the message source URI.")
_CaonMessageSrcIpAddressType_Type = InetAddressType
_CaonMessageSrcIpAddressType_Object = MibScalar
caonMessageSrcIpAddressType = _CaonMessageSrcIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 2, 2),
    _CaonMessageSrcIpAddressType_Type()
)
caonMessageSrcIpAddressType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    caonMessageSrcIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    caonMessageSrcIpAddressType.setDescription("This object indicates the type of IP address of the message source.")
_CaonMessageSrcIpAddress_Type = InetAddress
_CaonMessageSrcIpAddress_Object = MibScalar
caonMessageSrcIpAddress = _CaonMessageSrcIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 2, 3),
    _CaonMessageSrcIpAddress_Type()
)
caonMessageSrcIpAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    caonMessageSrcIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    caonMessageSrcIpAddress.setDescription("This object indicates the message source IP Address. The type of this address is determined by the value of caonMessageSrcIpAddressType.")
_CaonMessageSrcPort_Type = CiscoPort
_CaonMessageSrcPort_Object = MibScalar
caonMessageSrcPort = _CaonMessageSrcPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 2, 4),
    _CaonMessageSrcPort_Type()
)
caonMessageSrcPort.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    caonMessageSrcPort.setStatus("current")
if mibBuilder.loadTexts:
    caonMessageSrcPort.setDescription("This object indicates the message source port number.")


class _CaonNotificationName_Type(SnmpAdminString):
    """Custom type caonNotificationName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CaonNotificationName_Type.__name__ = "SnmpAdminString"
_CaonNotificationName_Object = MibScalar
caonNotificationName = _CaonNotificationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 2, 5),
    _CaonNotificationName_Type()
)
caonNotificationName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    caonNotificationName.setStatus("current")
if mibBuilder.loadTexts:
    caonNotificationName.setDescription("This object indicates the name of the custom notification type. This notification type is defined by the customer to identify the custom notification.")


class _CaonNotificationText_Type(SnmpAdminString):
    """Custom type caonNotificationText based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CaonNotificationText_Type.__name__ = "SnmpAdminString"
_CaonNotificationText_Object = MibScalar
caonNotificationText = _CaonNotificationText_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 2, 6),
    _CaonNotificationText_Type()
)
caonNotificationText.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    caonNotificationText.setStatus("current")
if mibBuilder.loadTexts:
    caonNotificationText.setDescription("This object indicates additional information regarding the custom notification. This notification text is defined by the customer to provide details related to the custom notification.")
_CaonSendResponseThreshold_Type = TimeTicks
_CaonSendResponseThreshold_Object = MibScalar
caonSendResponseThreshold = _CaonSendResponseThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 2, 7),
    _CaonSendResponseThreshold_Type()
)
caonSendResponseThreshold.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    caonSendResponseThreshold.setStatus("current")
if mibBuilder.loadTexts:
    caonSendResponseThreshold.setDescription("This object indicates the end point response time threshold that is configured in the Send bladelet. If the time to receive a response from the end point exceeds this threshold, then a caonSendResponseThresholdExceeded notification may be generated.")


class _CaonNotifEnableIndicators_Type(Bits):
    """Custom type caonNotifEnableIndicators based on Bits"""
    namedValues = NamedValues(
        *(("caonUpNotifEnabled", 0),
          ("caonDownNotifEnabled", 1),
          ("caonNewPepDeployedNotifEnabled", 2),
          ("caonMessageDeliveryFailedNotifEnabled", 3),
          ("caonSendResponseThresholdExceededNotifEnabled", 4),
          ("caonCustomNotifEnabled", 5))
    )

_CaonNotifEnableIndicators_Type.__name__ = "Bits"
_CaonNotifEnableIndicators_Object = MibScalar
caonNotifEnableIndicators = _CaonNotifEnableIndicators_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 1, 2, 8),
    _CaonNotifEnableIndicators_Type()
)
caonNotifEnableIndicators.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caonNotifEnableIndicators.setStatus("current")
if mibBuilder.loadTexts:
    caonNotifEnableIndicators.setDescription("This object specifies whether the SNMP notifications will or will not be sent. If the 'caonUpNotifEnabled' bit is set, then caonUp notification will be sent when AON data plane bootstraps successfully. If the 'caonUpNotifEnabled' bit is not set, caonUp notification will not be sent. If the 'caonDownNotifEnabled' bit is set, then caonDown notification will be sent when the AON data plane goes down. If the 'caonDownNotifEnabled' bit is not set, caonDown notification will not be sent. If the 'caonNewPepDeployedNotifEnabled' bit is set, then caonNewPepDeployed notification will be sent when a new PEP is deployed successfully after AON bootstrap. If the 'caonNewPepDeployedNotifEnabled' bit is not set, caonNewPepDeployed notification will not be sent. If the 'caonMessageDeliveryFailedNotifEnabled' bit is set, then caonMessageDeliveryFailed notification will be sent when a message cannot be delivered to the end point. If the 'caonMessageDeliveryFailedNotifEnabled' bit is not set, caonMessageDeliveredFailed notification will not be sent. If the 'caonSendResponseThresholdExceededNotifEnabled' bit is set, then caonSendResponseThresholdExceeded notification will be sent when the end point response time exceeds the threshold value specified in Send Bladelet. If the bit 'caonSendResponseThresholdExceededNotifEnabled' is not set, caonSendResponseThresholdExceeded notification will not be sent. If the 'caonCustomNotifEnabled' bit is set, caonCustomNotification will be sent. If the 'caonCustomNotifEnabled' bit is not set, caonCustomNotification will not be sent.")
_CiscoAonStatusMIBConform_ObjectIdentity = ObjectIdentity
ciscoAonStatusMIBConform = _CiscoAonStatusMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2)
)
_CiscoAonStatusMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAonStatusMIBCompliances = _CiscoAonStatusMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 1)
)
_CiscoAonStatusMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAonStatusMIBGroups = _CiscoAonStatusMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2)
)

# Managed Objects groups

caonNodeObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 1)
)
caonNodeObjectGroup.setObjects(
      *(("CISCO-AON-STATUS-MIB", "caonNodeState"),
        ("CISCO-AON-STATUS-MIB", "caonBootTime"),
        ("CISCO-AON-STATUS-MIB", "caonLastActivateTime"),
        ("CISCO-AON-STATUS-MIB", "caonReceivedMessages"),
        ("CISCO-AON-STATUS-MIB", "caonAmcIpAddressType"),
        ("CISCO-AON-STATUS-MIB", "caonAmcIpAddress"),
        ("CISCO-AON-STATUS-MIB", "caonPepCount"),
        ("CISCO-AON-STATUS-MIB", "caonCounterDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    caonNodeObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    caonNodeObjectGroup.setDescription("A collection of objects providing the AON node information.")

caonPepObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 2)
)
caonPepObjectGroup.setObjects(
      *(("CISCO-AON-STATUS-MIB", "caonPepName"),
        ("CISCO-AON-STATUS-MIB", "caonPepStyle"),
        ("CISCO-AON-STATUS-MIB", "caonPepReceivedMessages"),
        ("CISCO-AON-STATUS-MIB", "caonPepFailures"),
        ("CISCO-AON-STATUS-MIB", "caonPepSecurityFailures"))
)
if mibBuilder.loadTexts:
    caonPepObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    caonPepObjectGroup.setDescription("A collection of objects providing information about a PEP.")

caonPepEndPointObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 3)
)
caonPepEndPointObjectGroup.setObjects(
      *(("CISCO-AON-STATUS-MIB", "caonPepEndPointUrl"),
        ("CISCO-AON-STATUS-MIB", "caonEndPointAttemptedMessages"),
        ("CISCO-AON-STATUS-MIB", "caonOneWayDeliveredMessages"),
        ("CISCO-AON-STATUS-MIB", "caonOneWayFailedMessages"),
        ("CISCO-AON-STATUS-MIB", "caonReqResponseDeliveredMessages"),
        ("CISCO-AON-STATUS-MIB", "caonReqResponseFailedMessages"),
        ("CISCO-AON-STATUS-MIB", "caonEndPointMinResponseTime"),
        ("CISCO-AON-STATUS-MIB", "caonEndPointMaxResponseTime"),
        ("CISCO-AON-STATUS-MIB", "caonEndPointAvgResponseTime"))
)
if mibBuilder.loadTexts:
    caonPepEndPointObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    caonPepEndPointObjectGroup.setDescription("A collection of objects providing information about a PEP end point.")

caonNotificationObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 4)
)
caonNotificationObjectGroup.setObjects(
      *(("CISCO-AON-STATUS-MIB", "caonMessageSrcIpAddressType"),
        ("CISCO-AON-STATUS-MIB", "caonMessageSrcIpAddress"),
        ("CISCO-AON-STATUS-MIB", "caonMessageSrcPort"),
        ("CISCO-AON-STATUS-MIB", "caonNotificationName"))
)
if mibBuilder.loadTexts:
    caonNotificationObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    caonNotificationObjectGroup.setDescription("Conformance group for objects contained in the notifications.")

caonCustomNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 11)
)
caonCustomNotifObjectsGroup.setObjects(
      *(("CISCO-AON-STATUS-MIB", "caonNotificationName"),
        ("CISCO-AON-STATUS-MIB", "caonNotificationText"))
)
if mibBuilder.loadTexts:
    caonCustomNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    caonCustomNotifObjectsGroup.setDescription("A collection of objects providing information about caonCustomNotification.")

caonMessageDeliveryFailedNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 12)
)
caonMessageDeliveryFailedNotifObjectsGroup.setObjects(
      *(("CISCO-AON-STATUS-MIB", "caonMessageSrcUri"),
        ("CISCO-AON-STATUS-MIB", "caonMessageSrcIpAddressType"),
        ("CISCO-AON-STATUS-MIB", "caonMessageSrcIpAddress"),
        ("CISCO-AON-STATUS-MIB", "caonMessageSrcPort"))
)
if mibBuilder.loadTexts:
    caonMessageDeliveryFailedNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    caonMessageDeliveryFailedNotifObjectsGroup.setDescription("A collection of objects providing information about caonMessageDeliveryFailed notification")

caonNotifEnableObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 13)
)
caonNotifEnableObjectsGroup.setObjects(
    ("CISCO-AON-STATUS-MIB", "caonNotifEnableIndicators")
)
if mibBuilder.loadTexts:
    caonNotifEnableObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    caonNotifEnableObjectsGroup.setDescription("A collection of objects for enabling or disabling SNMP notifications.")

caonSendThresholdExceededNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 14)
)
caonSendThresholdExceededNotifObjectsGroup.setObjects(
    ("CISCO-AON-STATUS-MIB", "caonSendResponseThreshold")
)
if mibBuilder.loadTexts:
    caonSendThresholdExceededNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    caonSendThresholdExceededNotifObjectsGroup.setDescription("A collection of objects providing information about caonSendResponseThresholdExceeded notification")


# Notification objects

caonUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 0, 1)
)
if mibBuilder.loadTexts:
    caonUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caonUp.setDescription("caonUp notification is sent when AON data plane is bootstrapped successfully and AON is ready to process messages.")

caonDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 0, 2)
)
if mibBuilder.loadTexts:
    caonDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caonDown.setDescription("caonDown notification is sent when AON data plane goes down. AON data plane might be down as a result of an administrative command i.e. stopping AON via CLI command or deactivating the node from AMC or due to abnormal termination of AON data plane. If there is a hardware failure on the AON box then the notification might not be triggered.")

caonNewPepDeployed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 0, 3)
)
caonNewPepDeployed.setObjects(
    ("CISCO-AON-STATUS-MIB", "caonPepName")
)
if mibBuilder.loadTexts:
    caonNewPepDeployed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caonNewPepDeployed.setDescription("This notification is sent if a new PEP is deployed after AON has bootstrapped successfully. caonPepName identifies the name of the new PEP.")

caonMessageDeliveryFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 0, 4)
)
caonMessageDeliveryFailed.setObjects(
      *(("CISCO-AON-STATUS-MIB", "caonPepEndPointUrl"),
        ("CISCO-AON-STATUS-MIB", "caonMessageSrcUri"),
        ("CISCO-AON-STATUS-MIB", "caonMessageSrcIpAddressType"),
        ("CISCO-AON-STATUS-MIB", "caonMessageSrcIpAddress"),
        ("CISCO-AON-STATUS-MIB", "caonMessageSrcPort"))
)
if mibBuilder.loadTexts:
    caonMessageDeliveryFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caonMessageDeliveryFailed.setDescription("This notification is sent if a message cannot be delivered to the end point. caonMessageEndPointURL identifies the end point to which the message was being delivered to. The message source is either identified by caonMessageSrcUri or (caonMessageSrcIpAddr and caonMessageSrcPort).")

caonSendResponseThresholdExceeded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 0, 5)
)
caonSendResponseThresholdExceeded.setObjects(
      *(("CISCO-AON-STATUS-MIB", "caonPepEndPointUrl"),
        ("CISCO-AON-STATUS-MIB", "caonSendResponseThreshold"))
)
if mibBuilder.loadTexts:
    caonSendResponseThresholdExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caonSendResponseThresholdExceeded.setDescription("This notification is sent if the destination end point response time exceeds the threshold value specified in the Send Bladelet. caonPepEndPointUrl identifies the URI of the end point the message was being delivered to. caonSendResponseThreshold identifies the end point response time threshold value configured in the Send bladelet.")

caonCustomNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 0, 6)
)
caonCustomNotification.setObjects(
      *(("CISCO-AON-STATUS-MIB", "caonNotificationName"),
        ("CISCO-AON-STATUS-MIB", "caonNotificationText"))
)
if mibBuilder.loadTexts:
    caonCustomNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caonCustomNotification.setDescription("This notification could be triggered during PEP execution. Currently this is triggered from the Notify Bladelet if the customer specified condition evaluates to true and the notification type selected is SNMP. This provides a way to extend the AON platform to generate customer defined notifications based on customer specified conditions. caonNotificationName identifies the name of the customer defined notification type. caonNotificationText identifies the notification text for the custom notification.")


# Notifications groups

caonUpNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 5)
)
caonUpNotificationGroup.setObjects(
    ("CISCO-AON-STATUS-MIB", "caonUp")
)
if mibBuilder.loadTexts:
    caonUpNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caonUpNotificationGroup.setDescription("A collection of notification for signaling that AON data plane is ready to process messages.")

caonDownNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 6)
)
caonDownNotificationGroup.setObjects(
    ("CISCO-AON-STATUS-MIB", "caonDown")
)
if mibBuilder.loadTexts:
    caonDownNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caonDownNotificationGroup.setDescription("A collection of notification for signaling that AON data plane is down.")

caonNewPepDeployedNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 7)
)
caonNewPepDeployedNotifGroup.setObjects(
    ("CISCO-AON-STATUS-MIB", "caonNewPepDeployed")
)
if mibBuilder.loadTexts:
    caonNewPepDeployedNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caonNewPepDeployedNotifGroup.setDescription("A collection of notification for signaling that a new PEP has been deployed to the AON node.")

caonSendThresholdExceededNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 8)
)
caonSendThresholdExceededNotifGroup.setObjects(
    ("CISCO-AON-STATUS-MIB", "caonSendResponseThresholdExceeded")
)
if mibBuilder.loadTexts:
    caonSendThresholdExceededNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caonSendThresholdExceededNotifGroup.setDescription("A collection of notification for signaling that a destination end point response time exceeded the threshold value specified in the Send Bladelet.")

caonMessageDeliveryFailedNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 9)
)
caonMessageDeliveryFailedNotifGroup.setObjects(
    ("CISCO-AON-STATUS-MIB", "caonMessageDeliveryFailed")
)
if mibBuilder.loadTexts:
    caonMessageDeliveryFailedNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caonMessageDeliveryFailedNotifGroup.setDescription("A collection of notification for signaling that a message could not be delivered to the end point.")

caonCustomNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 2, 10)
)
caonCustomNotifGroup.setObjects(
    ("CISCO-AON-STATUS-MIB", "caonCustomNotification")
)
if mibBuilder.loadTexts:
    caonCustomNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caonCustomNotifGroup.setDescription("A collection of notification for signaling that a custom notification has been triggered from Notification bladelet during PEP execution.")


# Agent capabilities


# Module compliance

ciscoAonStatusMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 646, 2, 1, 1)
)
ciscoAonStatusMIBCompliance.setObjects(
      *(("CISCO-AON-STATUS-MIB", "caonNodeObjectGroup"),
        ("CISCO-AON-STATUS-MIB", "caonPepObjectGroup"),
        ("CISCO-AON-STATUS-MIB", "caonPepEndPointObjectGroup"),
        ("CISCO-AON-STATUS-MIB", "caonUpNotificationGroup"),
        ("CISCO-AON-STATUS-MIB", "caonDownNotificationGroup"),
        ("CISCO-AON-STATUS-MIB", "caonNewPepDeployedNotifGroup"),
        ("CISCO-AON-STATUS-MIB", "caonSendThresholdExceededNotifGroup"),
        ("CISCO-AON-STATUS-MIB", "caonMessageDeliveryFailedNotifGroup"),
        ("CISCO-AON-STATUS-MIB", "caonCustomNotifGroup"),
        ("CISCO-AON-STATUS-MIB", "caonNotificationObjectGroup"),
        ("CISCO-AON-STATUS-MIB", "caonCustomNotifObjectsGroup"),
        ("CISCO-AON-STATUS-MIB", "caonMessageDeliveryFailedNotifObjectsGroup"),
        ("CISCO-AON-STATUS-MIB", "caonSendThresholdExceededNotifObjectsGroup"),
        ("CISCO-AON-STATUS-MIB", "caonNotifEnableObjectsGroup"))
)
if mibBuilder.loadTexts:
    ciscoAonStatusMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAonStatusMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco AON Status MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-AON-STATUS-MIB",
    **{"ciscoAonStatusMIB": ciscoAonStatusMIB,
       "ciscoAonStatusMIBNotifs": ciscoAonStatusMIBNotifs,
       "caonUp": caonUp,
       "caonDown": caonDown,
       "caonNewPepDeployed": caonNewPepDeployed,
       "caonMessageDeliveryFailed": caonMessageDeliveryFailed,
       "caonSendResponseThresholdExceeded": caonSendResponseThresholdExceeded,
       "caonCustomNotification": caonCustomNotification,
       "ciscoAonStatusMIBObjects": ciscoAonStatusMIBObjects,
       "caonSystemInfo": caonSystemInfo,
       "caonNodeState": caonNodeState,
       "caonBootTime": caonBootTime,
       "caonLastActivateTime": caonLastActivateTime,
       "caonReceivedMessages": caonReceivedMessages,
       "caonAmcIpAddressType": caonAmcIpAddressType,
       "caonAmcIpAddress": caonAmcIpAddress,
       "caonPepCount": caonPepCount,
       "caonPepTable": caonPepTable,
       "caonPepEntry": caonPepEntry,
       "caonPepIndex": caonPepIndex,
       "caonPepName": caonPepName,
       "caonPepStyle": caonPepStyle,
       "caonPepReceivedMessages": caonPepReceivedMessages,
       "caonPepFailures": caonPepFailures,
       "caonPepSecurityFailures": caonPepSecurityFailures,
       "caonPepEndPointTable": caonPepEndPointTable,
       "caonPepEndPointEntry": caonPepEndPointEntry,
       "caonPepEndPointIndex": caonPepEndPointIndex,
       "caonPepEndPointUrl": caonPepEndPointUrl,
       "caonEndPointAttemptedMessages": caonEndPointAttemptedMessages,
       "caonOneWayDeliveredMessages": caonOneWayDeliveredMessages,
       "caonOneWayFailedMessages": caonOneWayFailedMessages,
       "caonReqResponseDeliveredMessages": caonReqResponseDeliveredMessages,
       "caonReqResponseFailedMessages": caonReqResponseFailedMessages,
       "caonEndPointMinResponseTime": caonEndPointMinResponseTime,
       "caonEndPointMaxResponseTime": caonEndPointMaxResponseTime,
       "caonEndPointAvgResponseTime": caonEndPointAvgResponseTime,
       "caonCounterDiscontinuityTime": caonCounterDiscontinuityTime,
       "caonNotificationInfo": caonNotificationInfo,
       "caonMessageSrcUri": caonMessageSrcUri,
       "caonMessageSrcIpAddressType": caonMessageSrcIpAddressType,
       "caonMessageSrcIpAddress": caonMessageSrcIpAddress,
       "caonMessageSrcPort": caonMessageSrcPort,
       "caonNotificationName": caonNotificationName,
       "caonNotificationText": caonNotificationText,
       "caonSendResponseThreshold": caonSendResponseThreshold,
       "caonNotifEnableIndicators": caonNotifEnableIndicators,
       "ciscoAonStatusMIBConform": ciscoAonStatusMIBConform,
       "ciscoAonStatusMIBCompliances": ciscoAonStatusMIBCompliances,
       "ciscoAonStatusMIBCompliance": ciscoAonStatusMIBCompliance,
       "ciscoAonStatusMIBGroups": ciscoAonStatusMIBGroups,
       "caonNodeObjectGroup": caonNodeObjectGroup,
       "caonPepObjectGroup": caonPepObjectGroup,
       "caonPepEndPointObjectGroup": caonPepEndPointObjectGroup,
       "caonNotificationObjectGroup": caonNotificationObjectGroup,
       "caonUpNotificationGroup": caonUpNotificationGroup,
       "caonDownNotificationGroup": caonDownNotificationGroup,
       "caonNewPepDeployedNotifGroup": caonNewPepDeployedNotifGroup,
       "caonSendThresholdExceededNotifGroup": caonSendThresholdExceededNotifGroup,
       "caonMessageDeliveryFailedNotifGroup": caonMessageDeliveryFailedNotifGroup,
       "caonCustomNotifGroup": caonCustomNotifGroup,
       "caonCustomNotifObjectsGroup": caonCustomNotifObjectsGroup,
       "caonMessageDeliveryFailedNotifObjectsGroup": caonMessageDeliveryFailedNotifObjectsGroup,
       "caonNotifEnableObjectsGroup": caonNotifEnableObjectsGroup,
       "caonSendThresholdExceededNotifObjectsGroup": caonSendThresholdExceededNotifObjectsGroup}
)
