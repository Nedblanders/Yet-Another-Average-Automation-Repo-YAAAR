# SNMP MIB module (CISCO-SLB-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SLB-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:14:51 2026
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

(CiscoIpProtocol,
 CiscoPort) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoIpProtocol",
    "CiscoPort")

(entPhysicalParentRelPos,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalParentRelPos")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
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

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeInterval,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeInterval",
    "TruthValue")


# MODULE-IDENTITY

ciscoSlbMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161)
)
if mibBuilder.loadTexts:
    ciscoSlbMIB.setRevisions(
        ("2008-05-15 00:00",
         "2008-04-15 00:00",
         "2008-02-12 00:00",
         "2007-06-20 00:00",
         "2007-04-20 00:00",
         "2006-10-26 00:00",
         "2006-01-13 00:00",
         "2005-03-31 00:00",
         "2002-03-18 00:00",
         "2002-01-15 15:00",
         "2000-10-20 00:00",
         "2000-05-08 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSlbMIB.setLastUpdated("200805150000Z")
if mibBuilder.loadTexts:
    ciscoSlbMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSlbMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-slb@cisco.com")
if mibBuilder.loadTexts:
    ciscoSlbMIB.setDescription("The MIB for managing Server Load Balancing Manager(s), such as the Cisco IOS SLB product. This MIB includes instrumentation for the manager-side implementation of the Dynamic Feedback Protocol (DFP). A DFP uses the DFP protocol to communicate with DFP agents in order to obtain information about Servers. This MIB includes the objects required for implementing the load balancer management side of the Server/Application State Protocol (SASP). The load balancer is responsible for registering Members with a SASP-Agent. A Member is an entity that is defined on the load balancer to service Internet traffic. The responsibility of the Agent is to monitor the Members, and report a recommended weight to the load balancer. The weight is then used in load balancing decisions. Acronyms and terms: DFP Dynamic Feedback Protocol SASP Server to Application State Protocol GGSN Gateway GPRS Support Node GPRS General Packet Radio Service GTP GPRS Tunneling Protocol SASP Server/Application State Protocol SGSN Serving GPRS Support Node")


# Types definitions


# TEXTUAL-CONVENTIONS



class SlbServerString(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 96),
    )

    if mibBuilder.loadTexts:
        description = "The configured name associated with an SLB object."


class SlbPasswordString(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )

    if mibBuilder.loadTexts:
        description = "The string for the Dynamic Feedback Protocol (DFP) password. A zero-length value when writing this object will unset the password."


class SlbConnectionState(TextualConvention, Integer32):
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
              10,
              11)
        )
    )
    namedValues = NamedValues(
        *(("init", 1),
          ("synClient", 2),
          ("synServer", 3),
          ("synBoth", 4),
          ("estab", 5),
          ("finClient", 6),
          ("finServer", 7),
          ("closing", 8),
          ("zombie", 9),
          ("conclient", 10),
          ("conserver", 11))
    )

    if mibBuilder.loadTexts:
        description = "The state for TCP, UDP, and WSP connections being load-balanced by the SLB feature. Each protocol uses a subset of these states. 'init' : Connection has seen traffic and is in the process of being load-balanced. 'synClient': SLB has seen a client SYN for this connection. 'synServer': SLB has seen a server SYN for this connection. 'synBoth' : SLB has seen both client and server SYNs for this connection. 'estab' : Connection is established. 'finClient': SLB has seen a client FIN for this connection. 'finServer': SLB has seen a server FIN for this connection. 'closing' : Connection is in the process of coming down. 'zombie' : Connection exists but is not in use, waiting for timers to expire. 'conclient': Session has seen a connection request from client. 'conserver': Session has seen a connection request from server."


class SlbPredictor(TextualConvention, Integer32):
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
              10,
              11,
              12,
              13,
              14)
        )
    )
    namedValues = NamedValues(
        *(("roundRobin", 1),
          ("leastConns", 2),
          ("ipHash", 3),
          ("ipHashSrc", 4),
          ("ipHashDest", 5),
          ("urlHash", 6),
          ("forward", 7),
          ("leastLoaded", 8),
          ("httpCookieHash", 9),
          ("httpHeaderHash", 10),
          ("layer4PayloadHash", 11),
          ("responseTime", 12),
          ("leastBandwidth", 13),
          ("httpContentHash", 14))
    )

    if mibBuilder.loadTexts:
        description = "The predictor represents the load-balancing algorithm being used on a server farm to distribute load evenly among real servers. 'roundRobin' : assign evenly amongst real servers. 'leastConns' : assign to the real server with the least number of current connections. 'ipHash' : assign based on the hash value of the source IP and destination IP address. 'ipHashSrc' : assign based on the hash value of the source IP address. 'ipHashDest' : assign based on the hash value of the destination IP address. 'urlHash' : assign based on the hash value of the URL string. 'forward' : forward the connection to the appropriate next-hop as determined by a routing lookup on the destination IP address. 'leastLoaded' : assign to a real server that is least loaded/busy. The load information is available from agents(DFP, SASP etc). 'httpCookieHash' : assign based on the hash value of the HTTP Cookie value. 'httpHeaderHash' : assign based on the hash value of the HTTP Header Name. 'layer4PayloadHash' : assign to real server based on the hash value (of configured attributes) of the layer 4 payload. 'responseTime' : assign to real server with lowest average response time(for the configured method). 'leastBandwidth' : assign to a real server which has least traffic/bandwidth in a given sampling period. 'httpContentHash' : assign to real server based on the hash value (of configured attributes) of the HTTP payload."


class SlbRealServerState(TextualConvention, Integer32):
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
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18)
        )
    )
    namedValues = NamedValues(
        *(("outOfService", 1),
          ("inService", 2),
          ("failed", 3),
          ("readyToTest", 4),
          ("testing", 5),
          ("maxConnsThrottle", 6),
          ("maxClientsThrottle", 7),
          ("dfpThrottle", 8),
          ("probeFailed", 9),
          ("probeTesting", 10),
          ("operWait", 11),
          ("testWait", 12),
          ("inbandProbeFailed", 13),
          ("returnCodeFailed", 14),
          ("arpFailed", 15),
          ("standby", 16),
          ("inactive", 17),
          ("maxLoad", 18))
    )

    if mibBuilder.loadTexts:
        description = "The server state represents the state of a real server being load-balanced by SLB. 'outOfService' : Server is not in use by SLB as a destination for client connections. This state can be written and read. 'inService' : Server is in use as a destination for SLB client connections. This state can be written and read. 'failed' : Server has failed and will not be retried for retry timer seconds. This state can only be read. 'readyToTest' : Server has failed and has an expired retry timer, test connections will begin flow to it soon. This state can only be read. 'testing' : Server has failed and been given another test connection, success of this connection is not known yet. This state can only be read. 'maxConnsThrottle' : Server has reached its maximum number of connections and is no longer being given connections. This state can only be read. 'maxClientsThrottle': Server has reached the maximum allowed clients. This state can only be read. 'dfpThrottle' : DFP has lowered the weight of this server to throttle level, so that no new connections will be assigned to it until DFP raises its weight. This state can only be read. 'probeFailed' : SLB probe to this this server has failed. No new connections will be assigned to it until a probe to this server succeeds. This state can only be read. 'probeTesting' : Server has received a test probe from SLB. This state can only be read. 'operWait' : Server is ready to go operational, but is waiting for the associated redirect virtual to be inservice. This state can only be read. 'testWait' : Server is ready to be tested. This state is applicable only when the server is used for http redirect load balancing. This state can only be read. 'inbandProbeFailed': Server has failed the inband Health Probe agent. This state can only be read. 'returnCodeFailed' : Server has been disabled because it returned an HTTP code that matched a configured value. This state can only be read. 'arpFailed' : ARP request to this server has failed. This state can only be read. 'standby' : Server is in standby state. No connections will be assigned to it, unless the primary server fails. This state can be written and read. 'inactive' : Server is disabled as it has become inactive such as in the case when the real server is not associated to any server farm.This state can only be read. 'maxLoad' : Server is disabled as it hit max-load. This state can only be read."


class SlbVirtualServState(TextualConvention, Integer32):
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
              7)
        )
    )
    namedValues = NamedValues(
        *(("outOfService", 1),
          ("inService", 2),
          ("standby", 3),
          ("inOperReal", 4),
          ("stbInOperReal", 5),
          ("testReal", 6),
          ("outOfMemory", 7))
    )

    if mibBuilder.loadTexts:
        description = "The state of SLB virtual server 'outOfService' : Virtual server is not active and is not affecting client traffic in any way. 'inService' : Virtual server is active and is load-balancing matching client traffic to available real servers. 'standby' : Virtual server is a backup for a virtual server on another SLB device, and is currently inactive. 'inOperReal' : Real server associated with this redirect virtual server is not operational. This state can only be read. 'stbInOperReal': Real server associated with this redirect virtual server is not operational, and this virtual server is in standby state. This state can only be read. 'testReal' : This is a redirect virtual server and the real server associated with it is being tested. This state can only be read. 'outOfMemory' : Virtual server is not enabled because it does not have enough memory to hold the configured matching policy information. This state can only be read."


class SlbVirtualService(TextualConvention, Integer32):
    status = "current"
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
        *(("none", 1),
          ("ftp", 2),
          ("wsp", 3),
          ("gtp", 4),
          ("rtsp", 5))
    )

    if mibBuilder.loadTexts:
        description = "The special service configured for this virtual server. Such a specification ensures that session(s) for a given protocol are tracked and assigned to the same real machine. These services include: 'ftp' : File Transfer Protocol 'wsp' : Wireless Session Protocol 'gtp' : GPRS Tunnelling Protocol 'rtsp': Real-Time Streaming Protocol"


class SlbDfpAgentState(TextualConvention, Integer32):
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
        *(("notOpen", 1),
          ("trying", 2),
          ("connecting", 3),
          ("open", 4),
          ("failed", 5),
          ("securityError", 6))
    )

    if mibBuilder.loadTexts:
        description = "The status of a remote Dynamic Feedback Protocol (DFP) agent as it appears to a local DFP manager. 'notOpen' : The initial state when the DFP Agent block is instantiated. 'trying' : The state when the Agent tries to open the socket to the DFP manger. 'connecting' : The state when the Agent opens the socket, and is connecting to the DFP manager. 'open' : The state when an Agent is talking to the DFP manager. This is the desirable place to be. 'failed' : The state when there is an error in the data, or when the maximum number of retries is reached. 'securityError' : The state when there is a security error in the received message. Either there is no security vector when one was required, or the MD5 string in the message did not match the expected result (password not correct)."


class SlbSaspLBHealth(TextualConvention, Integer32):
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
        *(("other", 1),
          ("idle", 2),
          ("down", 3),
          ("saturated", 4),
          ("overUsed", 5),
          ("msgLimitReached", 6),
          ("heavyLoad", 7),
          ("moderateLoad", 8),
          ("lightLoad", 9),
          ("healthy", 10))
    )

    if mibBuilder.loadTexts:
        description = "The Load Balancer Health that is reported to the SASP Agent in the Set Load Balancer State Message. This value represents the load balancers ability to handle SASP messages. 'other' : The load balancer health when none of the other values apply. 'idle' : SASP is enabled on the load balancer, but no SASP Agents or Members are configured. 'down' : The load balancer cannot handle any SASP messages at this time. 'saturated' : The load balancer is failing to process SASP messages in a timely manner, and messages are being lost. 'overUsed' : The load balancer is failing to process SASP messages in a timely manner. 'msgLimitReached': The load balancer has reached it functional limit in its ability to handle SASP messages. Additional work should be avoided. 'heavyLoad' : A plethora of SASP messages are sent and received for a modest to large number of SASP Agents and Members. 'moderateLoad' : SASP messages are sent on a regular basis for a small to modest number of SASP Agents and Members. 'lightLoad' : SASP messages are sent and received on a consistent basis, over a long period of time, for a small number of SASP Agents and Members. 'healthy' : SASP messages are sporadically being sent and received by the load balancer for a small number of SASP Agents and Members."


class SlbSaspRedundancy(TextualConvention, Integer32):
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
        *(("other", 1),
          ("master", 2),
          ("backup", 3))
    )

    if mibBuilder.loadTexts:
        description = "The redundancy state of the Load Balancer. 'other' : The redundant state of the Load Balancer when none of the other states apply. 'master' : The redundant state of the Load Balancer if it is not in a redundant setup, or is the active system used in a redundant setup. 'backup' : The redundant state of the Load Balancer if it is the idle system in a redundant setup."


class SlbSaspAgentState(TextualConvention, Integer32):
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("initialized", 2),
          ("closed", 3),
          ("trying", 4),
          ("connecting", 5),
          ("established", 6),
          ("downTrying", 7),
          ("downDuplicate", 8),
          ("down", 9))
    )

    if mibBuilder.loadTexts:
        description = "The status of a remote Server Application State Protocol (SASP) Agent as it appears to a local SASP manager. 'other' : The state the Agent enters when none of the other states apply. 'initialized' : The initial state when the SASP Agent memory is created. 'closed' : The state the SASP Agent enters when the SASP functionality is disabled, but the Agent has not been removed. 'trying' : The state when the Agent tries to open the socket to the SASP manger. 'connecting' : The state when the SASP Manager opens the socket, and is connecting to the SASP Agent. 'established' : The state when an Agent is communicating with the SASP manager. This is the desirable place to be. 'downTrying' : The state when there is a communication failure with the SASP Agent, and the load balancer is attempting to reconnect to the Agent. 'downDuplicate' : The Agent enters this state if a duplicate load balancer identifier is detected on the network. 'down' : The state of the Agent when there is a communication failure, and the load balancer is unable to re-establish the connection."


class SlbNatSetting(TextualConvention, Integer32):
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
        *(("noNat", 1),
          ("clientNat", 2),
          ("serverNat", 3),
          ("clientAndServerNat", 4))
    )

    if mibBuilder.loadTexts:
        description = "The current network address translation (NAT) setting for a server farm. 'noNat' : The server farm is not configured for NAT. 'clientNat' : The server farm is configured to translate client IP addresses. 'serverNat' : The server farm is configured to translate server IP addresses. 'clientAndServerNat': The server farm is configured to translate client and server IP addresses."


# MIB Managed Objects in the order of their OIDs

_CiscoSlbMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSlbMIBObjects = _CiscoSlbMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1)
)
_SlbStats_ObjectIdentity = ObjectIdentity
slbStats = _SlbStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1)
)
_SlbStatsTable_Object = MibTable
slbStatsTable = _SlbStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1)
)
if mibBuilder.loadTexts:
    slbStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsTable.setDescription("A table of SLB statistics for all local SLB entities.")
_SlbStatsTableEntry_Object = MibTableRow
slbStatsTableEntry = _SlbStatsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1)
)
slbStatsTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
)
if mibBuilder.loadTexts:
    slbStatsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsTableEntry.setDescription("A list of SLB statistics for a particular SLB entity.")
_SlbEntity_Type = Unsigned32
_SlbEntity_Object = MibTableColumn
slbEntity = _SlbEntity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 1),
    _SlbEntity_Type()
)
slbEntity.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbEntity.setStatus("current")
if mibBuilder.loadTexts:
    slbEntity.setDescription("The SLB instance reference number for this server. This allows multiple SLB's to exist on the same SNMP system. This object's value generally corresponds to the slot number where the module resides.")
_SlbStatsUnassistedSwitchingPkts_Type = Counter32
_SlbStatsUnassistedSwitchingPkts_Object = MibTableColumn
slbStatsUnassistedSwitchingPkts = _SlbStatsUnassistedSwitchingPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 2),
    _SlbStatsUnassistedSwitchingPkts_Type()
)
slbStatsUnassistedSwitchingPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsUnassistedSwitchingPkts.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsUnassistedSwitchingPkts.setUnits("packets")
if mibBuilder.loadTexts:
    slbStatsUnassistedSwitchingPkts.setDescription("The number of packets forwarded by the Software Load Balancing manager's software.")
_SlbStatsUnassistedSwitchingHCPks_Type = Counter64
_SlbStatsUnassistedSwitchingHCPks_Object = MibTableColumn
slbStatsUnassistedSwitchingHCPks = _SlbStatsUnassistedSwitchingHCPks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 3),
    _SlbStatsUnassistedSwitchingHCPks_Type()
)
slbStatsUnassistedSwitchingHCPks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsUnassistedSwitchingHCPks.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsUnassistedSwitchingHCPks.setUnits("packets")
if mibBuilder.loadTexts:
    slbStatsUnassistedSwitchingHCPks.setDescription("The number of packets forwarded by the Software Load Balancing manager's software. This is the 64-bit version of slbStatsUnassistedPkts.")
_SlbStatsAssistedSwitchingPkts_Type = Counter32
_SlbStatsAssistedSwitchingPkts_Object = MibTableColumn
slbStatsAssistedSwitchingPkts = _SlbStatsAssistedSwitchingPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 4),
    _SlbStatsAssistedSwitchingPkts_Type()
)
slbStatsAssistedSwitchingPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsAssistedSwitchingPkts.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsAssistedSwitchingPkts.setUnits("packets")
if mibBuilder.loadTexts:
    slbStatsAssistedSwitchingPkts.setDescription("The number of packets handled by SLB which were switched via the highest-performance switching path.")
_SlbStatsAssistedSwitchingHCPkts_Type = Counter64
_SlbStatsAssistedSwitchingHCPkts_Object = MibTableColumn
slbStatsAssistedSwitchingHCPkts = _SlbStatsAssistedSwitchingHCPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 5),
    _SlbStatsAssistedSwitchingHCPkts_Type()
)
slbStatsAssistedSwitchingHCPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsAssistedSwitchingHCPkts.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsAssistedSwitchingHCPkts.setUnits("packets")
if mibBuilder.loadTexts:
    slbStatsAssistedSwitchingHCPkts.setDescription("The number of packets handled by SLB which were switched via the highest-performance switching path. This is the 64-bit version of slbStatsAssistedSwitchingPkts.")
_SlbStatsCreatedConnections_Type = Counter32
_SlbStatsCreatedConnections_Object = MibTableColumn
slbStatsCreatedConnections = _SlbStatsCreatedConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 6),
    _SlbStatsCreatedConnections_Type()
)
slbStatsCreatedConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsCreatedConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsCreatedConnections.setUnits("connections")
if mibBuilder.loadTexts:
    slbStatsCreatedConnections.setDescription("The number of TCP and UDP connections created since SLB was configured. TCP connections are created after seeing a SYN for a connection. UDP connections are created based on the source and destination and are removed based on a timer.")
_SlbStatsCreatedHCConnections_Type = Counter64
_SlbStatsCreatedHCConnections_Object = MibTableColumn
slbStatsCreatedHCConnections = _SlbStatsCreatedHCConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 7),
    _SlbStatsCreatedHCConnections_Type()
)
slbStatsCreatedHCConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsCreatedHCConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsCreatedHCConnections.setUnits("connections")
if mibBuilder.loadTexts:
    slbStatsCreatedHCConnections.setDescription("The number of connections created by SLB since it was configured. TCP connections are created after seeing a SYN for a connection. UDP connections are created based on the source and destination and are removed based on a timer. This is the 64-bit version of slbStatsCreatedConnections.")
_SlbStatsEstablishedConnections_Type = Counter32
_SlbStatsEstablishedConnections_Object = MibTableColumn
slbStatsEstablishedConnections = _SlbStatsEstablishedConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 8),
    _SlbStatsEstablishedConnections_Type()
)
slbStatsEstablishedConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsEstablishedConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsEstablishedConnections.setUnits("connections")
if mibBuilder.loadTexts:
    slbStatsEstablishedConnections.setDescription("The number of connections established through SLB (reached the ESTAB state). TCP connections reach the ESTAB state after a SYN - SYN/ACK exchange. UDP connections reach the ESTAB state after data is sent from the client or server.")
_SlbStatsEstablishedHCConnections_Type = Counter64
_SlbStatsEstablishedHCConnections_Object = MibTableColumn
slbStatsEstablishedHCConnections = _SlbStatsEstablishedHCConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 9),
    _SlbStatsEstablishedHCConnections_Type()
)
slbStatsEstablishedHCConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsEstablishedHCConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsEstablishedHCConnections.setUnits("connections")
if mibBuilder.loadTexts:
    slbStatsEstablishedHCConnections.setDescription("The number of connections established through SLB (reached the ESTAB state). TCP connections reach the ESTAB state after a SYN - SYN/ACK exchange. UDP connections reach the ESTAB state after data is sent from the client or server. This is the 64-bit version of slbStatsEstablisedConnections.")
_SlbStatsDestroyedConnections_Type = Counter32
_SlbStatsDestroyedConnections_Object = MibTableColumn
slbStatsDestroyedConnections = _SlbStatsDestroyedConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 10),
    _SlbStatsDestroyedConnections_Type()
)
slbStatsDestroyedConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsDestroyedConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsDestroyedConnections.setUnits("connections")
if mibBuilder.loadTexts:
    slbStatsDestroyedConnections.setDescription("The number of TCP and UDP connections destroyed by SLB, either by TCPIP teardown or timeout. UDP connections can only be timed out.")
_SlbStatsDestroyedHCConnections_Type = Counter64
_SlbStatsDestroyedHCConnections_Object = MibTableColumn
slbStatsDestroyedHCConnections = _SlbStatsDestroyedHCConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 11),
    _SlbStatsDestroyedHCConnections_Type()
)
slbStatsDestroyedHCConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsDestroyedHCConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsDestroyedHCConnections.setUnits("connections")
if mibBuilder.loadTexts:
    slbStatsDestroyedHCConnections.setDescription("The number of TCP and UDP connections destroyed by SLB, either by TCPIP teardown or timeout. UDP connections can only be timed out. This is the 64-bit version of slbStatsDestroyedConnections.")
_SlbStatsReassignedConnections_Type = Counter32
_SlbStatsReassignedConnections_Object = MibTableColumn
slbStatsReassignedConnections = _SlbStatsReassignedConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 12),
    _SlbStatsReassignedConnections_Type()
)
slbStatsReassignedConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsReassignedConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsReassignedConnections.setUnits("connections")
if mibBuilder.loadTexts:
    slbStatsReassignedConnections.setDescription("The number of TCP and UDP connections reassigned from one real server to another.")
_SlbStatsReassignedHCConnections_Type = Counter64
_SlbStatsReassignedHCConnections_Object = MibTableColumn
slbStatsReassignedHCConnections = _SlbStatsReassignedHCConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 13),
    _SlbStatsReassignedHCConnections_Type()
)
slbStatsReassignedHCConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsReassignedHCConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsReassignedHCConnections.setUnits("connections")
if mibBuilder.loadTexts:
    slbStatsReassignedHCConnections.setDescription("The number of TCP and UDP connections reassigned from one real server to another. This is the 64-bit version of slbStatsReassignedConnections.")
_SlbStatsZombies_Type = Counter32
_SlbStatsZombies_Object = MibTableColumn
slbStatsZombies = _SlbStatsZombies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 14),
    _SlbStatsZombies_Type()
)
slbStatsZombies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsZombies.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsZombies.setUnits("zombies")
if mibBuilder.loadTexts:
    slbStatsZombies.setDescription("The number of TCP and UDP connections currently in the zombie state waiting for timers to expire.")
_SlbStatsHCZombies_Type = Counter64
_SlbStatsHCZombies_Object = MibTableColumn
slbStatsHCZombies = _SlbStatsHCZombies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 1, 1, 1, 15),
    _SlbStatsHCZombies_Type()
)
slbStatsHCZombies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStatsHCZombies.setStatus("current")
if mibBuilder.loadTexts:
    slbStatsHCZombies.setUnits("zombies")
if mibBuilder.loadTexts:
    slbStatsHCZombies.setDescription("The number of TCP and UDP connections currently in the zombie state waiting for timers to expire. This is the 64-bit version of slbStatsZombies.")
_SlbServerFarms_ObjectIdentity = ObjectIdentity
slbServerFarms = _SlbServerFarms_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 2)
)
_SlbServerFarmTable_Object = MibTable
slbServerFarmTable = _SlbServerFarmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 2, 1)
)
if mibBuilder.loadTexts:
    slbServerFarmTable.setStatus("current")
if mibBuilder.loadTexts:
    slbServerFarmTable.setDescription("This is a table of server farms, each of which is a group of real servers to be used by SLB for load balancing. Columnar objects can be modified when the row is 'active'. Rows can be created and destroyed. Entries are added to this table via slbServerFarmRowStatus in accordance with the RowStatus convention.")
_SlbServerFarmTableEntry_Object = MibTableRow
slbServerFarmTableEntry = _SlbServerFarmTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 2, 1, 1)
)
slbServerFarmTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbServerFarmName"),
)
if mibBuilder.loadTexts:
    slbServerFarmTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbServerFarmTableEntry.setDescription("Information about a particular server farm served by a particular local SLB entity.")
_SlbServerFarmName_Type = SlbServerString
_SlbServerFarmName_Object = MibTableColumn
slbServerFarmName = _SlbServerFarmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 2, 1, 1, 1),
    _SlbServerFarmName_Type()
)
slbServerFarmName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbServerFarmName.setStatus("current")
if mibBuilder.loadTexts:
    slbServerFarmName.setDescription("The name of server farm.")


class _SlbServerFarmPredictor_Type(SlbPredictor):
    """Custom type slbServerFarmPredictor based on SlbPredictor"""
    defaultValue = 1


_SlbServerFarmPredictor_Type.__name__ = "SlbPredictor"
_SlbServerFarmPredictor_Object = MibTableColumn
slbServerFarmPredictor = _SlbServerFarmPredictor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 2, 1, 1, 2),
    _SlbServerFarmPredictor_Type()
)
slbServerFarmPredictor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbServerFarmPredictor.setStatus("current")
if mibBuilder.loadTexts:
    slbServerFarmPredictor.setDescription("The load balancing algorithm in use by the server farm for its real servers for the local SLB entity.")


class _SlbServerFarmNat_Type(SlbNatSetting):
    """Custom type slbServerFarmNat based on SlbNatSetting"""
    defaultValue = 1


_SlbServerFarmNat_Type.__name__ = "SlbNatSetting"
_SlbServerFarmNat_Object = MibTableColumn
slbServerFarmNat = _SlbServerFarmNat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 2, 1, 1, 3),
    _SlbServerFarmNat_Type()
)
slbServerFarmNat.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbServerFarmNat.setStatus("current")
if mibBuilder.loadTexts:
    slbServerFarmNat.setDescription("The type of NAT employed by the local SLB entity for servers in this server farm.")


class _SlbServerFarmNumberOfRealServers_Type(Unsigned32):
    """Custom type slbServerFarmNumberOfRealServers based on Unsigned32"""
    defaultValue = 0


_SlbServerFarmNumberOfRealServers_Type.__name__ = "Unsigned32"
_SlbServerFarmNumberOfRealServers_Object = MibTableColumn
slbServerFarmNumberOfRealServers = _SlbServerFarmNumberOfRealServers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 2, 1, 1, 4),
    _SlbServerFarmNumberOfRealServers_Type()
)
slbServerFarmNumberOfRealServers.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbServerFarmNumberOfRealServers.setStatus("current")
if mibBuilder.loadTexts:
    slbServerFarmNumberOfRealServers.setDescription("The number of real servers in this server farm.")


class _SlbServerFarmBindId_Type(Unsigned32):
    """Custom type slbServerFarmBindId based on Unsigned32"""
    defaultValue = 0


_SlbServerFarmBindId_Type.__name__ = "Unsigned32"
_SlbServerFarmBindId_Object = MibTableColumn
slbServerFarmBindId = _SlbServerFarmBindId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 2, 1, 1, 5),
    _SlbServerFarmBindId_Type()
)
slbServerFarmBindId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbServerFarmBindId.setStatus("current")
if mibBuilder.loadTexts:
    slbServerFarmBindId.setDescription("slbServerFarmBindId is used to identify one or more real servers for which slbDfpRealWeight applies to the real server's slbRealOperWeight. The identification is done by finding rows in slbServerFarmTable for which slbServerFarmBindId matches slbDfpRealBindId. For each identified server farm, extract the slbServerFarmName and use this value together with slbDfpRealIpAddress and slbDfpRealPort to identify the row in slbRealTable.")
_SlbServerFarmRowStatus_Type = RowStatus
_SlbServerFarmRowStatus_Object = MibTableColumn
slbServerFarmRowStatus = _SlbServerFarmRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 2, 1, 1, 6),
    _SlbServerFarmRowStatus_Type()
)
slbServerFarmRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbServerFarmRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    slbServerFarmRowStatus.setDescription("The object is used by a management station to create or delete the row entry in slbServerFarmTable following the RowStatus textual convention.")
_SlbRealServers_ObjectIdentity = ObjectIdentity
slbRealServers = _SlbRealServers_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3)
)
_SlbRealTable_Object = MibTable
slbRealTable = _SlbRealTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1)
)
if mibBuilder.loadTexts:
    slbRealTable.setStatus("current")
if mibBuilder.loadTexts:
    slbRealTable.setDescription("A table of real servers. Columnar objects can be modified when the row is 'active'. Rows can be created and destroyed. Entries are added to this table via slbRealRowStatus in accordance with the RowStatus convention.")
_SlbRealTableEntry_Object = MibTableRow
slbRealTableEntry = _SlbRealTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1)
)
slbRealTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbRealServerFarmName"),
    (0, "CISCO-SLB-MIB", "slbRealIpAddress"),
    (0, "CISCO-SLB-MIB", "slbRealPort"),
)
if mibBuilder.loadTexts:
    slbRealTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbRealTableEntry.setDescription("Information about a particular real server in a particular server farm, served by a particular local SLB entity.")
_SlbRealServerFarmName_Type = SlbServerString
_SlbRealServerFarmName_Object = MibTableColumn
slbRealServerFarmName = _SlbRealServerFarmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 1),
    _SlbRealServerFarmName_Type()
)
slbRealServerFarmName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbRealServerFarmName.setStatus("current")
if mibBuilder.loadTexts:
    slbRealServerFarmName.setDescription("The real server's server farm name.")
_SlbRealIpAddress_Type = IpAddress
_SlbRealIpAddress_Object = MibTableColumn
slbRealIpAddress = _SlbRealIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 2),
    _SlbRealIpAddress_Type()
)
slbRealIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbRealIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    slbRealIpAddress.setDescription("The IP address of real server.")
_SlbRealPort_Type = CiscoPort
_SlbRealPort_Object = MibTableColumn
slbRealPort = _SlbRealPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 3),
    _SlbRealPort_Type()
)
slbRealPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbRealPort.setStatus("current")
if mibBuilder.loadTexts:
    slbRealPort.setReference("slbServerFarmNat")
if mibBuilder.loadTexts:
    slbRealPort.setDescription("The TCP or UDP port of real server. This is used if SLB NAT is configured (see slbServerFarmNat). If SLB is not using NAT, this value will be 0.")


class _SlbRealState_Type(SlbRealServerState):
    """Custom type slbRealState based on SlbRealServerState"""
    defaultValue = 1


_SlbRealState_Type.__name__ = "SlbRealServerState"
_SlbRealState_Object = MibTableColumn
slbRealState = _SlbRealState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 4),
    _SlbRealState_Type()
)
slbRealState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbRealState.setStatus("current")
if mibBuilder.loadTexts:
    slbRealState.setDescription("The current state of real server.")
_SlbRealNumberOfConnections_Type = Gauge32
_SlbRealNumberOfConnections_Object = MibTableColumn
slbRealNumberOfConnections = _SlbRealNumberOfConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 5),
    _SlbRealNumberOfConnections_Type()
)
slbRealNumberOfConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbRealNumberOfConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbRealNumberOfConnections.setDescription("The number TCP and UDP connections currently assigned to this real server.")
_SlbRealNumberOfDummyConnections_Type = Unsigned32
_SlbRealNumberOfDummyConnections_Object = MibTableColumn
slbRealNumberOfDummyConnections = _SlbRealNumberOfDummyConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 6),
    _SlbRealNumberOfDummyConnections_Type()
)
slbRealNumberOfDummyConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbRealNumberOfDummyConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbRealNumberOfDummyConnections.setDescription("The current number of idle dummy connections that are not in use but are reserved for this real server to accomplish slow-start.")


class _SlbRealMaxConnections_Type(Unsigned32):
    """Custom type slbRealMaxConnections based on Unsigned32"""
    defaultValue = 4294967295


_SlbRealMaxConnections_Type.__name__ = "Unsigned32"
_SlbRealMaxConnections_Object = MibTableColumn
slbRealMaxConnections = _SlbRealMaxConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 7),
    _SlbRealMaxConnections_Type()
)
slbRealMaxConnections.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbRealMaxConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbRealMaxConnections.setDescription("The configured maximum number of concurrent connections which SLB will deliver to this real server.")


class _SlbRealAdminWeight_Type(Unsigned32):
    """Custom type slbRealAdminWeight based on Unsigned32"""
    defaultValue = 8

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_SlbRealAdminWeight_Type.__name__ = "Unsigned32"
_SlbRealAdminWeight_Object = MibTableColumn
slbRealAdminWeight = _SlbRealAdminWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 8),
    _SlbRealAdminWeight_Type()
)
slbRealAdminWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbRealAdminWeight.setStatus("current")
if mibBuilder.loadTexts:
    slbRealAdminWeight.setDescription("The user configured weight of the real server for the load-balancing algorithms. A weight of zero indicates that no new connections will be assigned to this real server. Higher weight values indicate to the load-balancing algorithms a higher availability of this real server to accept more work.")
_SlbRealOperWeight_Type = Gauge32
_SlbRealOperWeight_Object = MibTableColumn
slbRealOperWeight = _SlbRealOperWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 9),
    _SlbRealOperWeight_Type()
)
slbRealOperWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbRealOperWeight.setStatus("current")
if mibBuilder.loadTexts:
    slbRealOperWeight.setDescription("The actual operating weight of the real server used by the load-balancing algorithms. This can be adjusted dynamically by DFP. A weight of zero indicates that no new connections will be assigned to this real server. Higher weight values indicate to the load-balancing algorithms a higher availability of this real server to accept more work.")
_SlbRealMetric_Type = Gauge32
_SlbRealMetric_Object = MibTableColumn
slbRealMetric = _SlbRealMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 10),
    _SlbRealMetric_Type()
)
slbRealMetric.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbRealMetric.setStatus("current")
if mibBuilder.loadTexts:
    slbRealMetric.setDescription("The value used by the least connections load-balancing algorithm. It is the number of connections divided by the actual operating weight. New connections will be given to the server with the smaller metric.")


class _SlbRealReassign_Type(Unsigned32):
    """Custom type slbRealReassign based on Unsigned32"""
    defaultValue = 3


_SlbRealReassign_Type.__name__ = "Unsigned32"
_SlbRealReassign_Object = MibTableColumn
slbRealReassign = _SlbRealReassign_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 11),
    _SlbRealReassign_Type()
)
slbRealReassign.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbRealReassign.setStatus("current")
if mibBuilder.loadTexts:
    slbRealReassign.setDescription("The number of consecutive TCP SYNs sent to the real server with no answer before reassigning the connection to another real server.")


class _SlbRealRetryInterval_Type(TimeInterval):
    """Custom type slbRealRetryInterval based on TimeInterval"""
    defaultValue = 60


_SlbRealRetryInterval_Type.__name__ = "TimeInterval"
_SlbRealRetryInterval_Object = MibTableColumn
slbRealRetryInterval = _SlbRealRetryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 12),
    _SlbRealRetryInterval_Type()
)
slbRealRetryInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbRealRetryInterval.setStatus("current")
if mibBuilder.loadTexts:
    slbRealRetryInterval.setDescription("The time interval between retries while the server is in the Failed state.")


class _SlbRealFailedConnections_Type(Unsigned32):
    """Custom type slbRealFailedConnections based on Unsigned32"""
    defaultValue = 8


_SlbRealFailedConnections_Type.__name__ = "Unsigned32"
_SlbRealFailedConnections_Object = MibTableColumn
slbRealFailedConnections = _SlbRealFailedConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 13),
    _SlbRealFailedConnections_Type()
)
slbRealFailedConnections.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbRealFailedConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbRealFailedConnections.setDescription("The number of failed connections after which the real server goes to Failed state. A failed connection is when a SYN timeouts or a RST is received from the real server.")


class _SlbRealFailedClients_Type(Unsigned32):
    """Custom type slbRealFailedClients based on Unsigned32"""
    defaultValue = 8


_SlbRealFailedClients_Type.__name__ = "Unsigned32"
_SlbRealFailedClients_Object = MibTableColumn
slbRealFailedClients = _SlbRealFailedClients_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 14),
    _SlbRealFailedClients_Type()
)
slbRealFailedClients.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbRealFailedClients.setStatus("current")
if mibBuilder.loadTexts:
    slbRealFailedClients.setDescription("The number of connections with distinct client IP addresses which need to fail on this real server before it goes to Failed state. A failed connection is when a SYN timeouts or a RST is received from the real server.")
_SlbRealConsecutiveFails_Type = Gauge32
_SlbRealConsecutiveFails_Object = MibTableColumn
slbRealConsecutiveFails = _SlbRealConsecutiveFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 15),
    _SlbRealConsecutiveFails_Type()
)
slbRealConsecutiveFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbRealConsecutiveFails.setStatus("current")
if mibBuilder.loadTexts:
    slbRealConsecutiveFails.setDescription("The number of connection failures to this real server without a successful connection. A failed connection is when a SYN timeouts or a RST is received from the real server.")
_SlbRealTotalFails_Type = Counter32
_SlbRealTotalFails_Object = MibTableColumn
slbRealTotalFails = _SlbRealTotalFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 16),
    _SlbRealTotalFails_Type()
)
slbRealTotalFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbRealTotalFails.setStatus("current")
if mibBuilder.loadTexts:
    slbRealTotalFails.setDescription("The total number of times this real server has failed since the creation of this row.")
_SlbRealRowStatus_Type = RowStatus
_SlbRealRowStatus_Object = MibTableColumn
slbRealRowStatus = _SlbRealRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 17),
    _SlbRealRowStatus_Type()
)
slbRealRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbRealRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    slbRealRowStatus.setDescription("The object used by a management station to create or delete the row entry in slbRealTable following the RowStatus textual convention.")
_SlbRealTotalConnections_Type = Counter32
_SlbRealTotalConnections_Object = MibTableColumn
slbRealTotalConnections = _SlbRealTotalConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 18),
    _SlbRealTotalConnections_Type()
)
slbRealTotalConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbRealTotalConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbRealTotalConnections.setDescription("The number of assigned connections handled by this real server since this server was configured.")
_SlbRealHCTotalConnections_Type = Counter64
_SlbRealHCTotalConnections_Object = MibTableColumn
slbRealHCTotalConnections = _SlbRealHCTotalConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 3, 1, 1, 19),
    _SlbRealHCTotalConnections_Type()
)
slbRealHCTotalConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbRealHCTotalConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbRealHCTotalConnections.setDescription("The number of assigned connections handled by this real server since this server was configured. This is the 64-bit version of slbRealTotalConnections.")
_SlbVirtualServers_ObjectIdentity = ObjectIdentity
slbVirtualServers = _SlbVirtualServers_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4)
)
_SlbVirtualServerTable_Object = MibTable
slbVirtualServerTable = _SlbVirtualServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1)
)
if mibBuilder.loadTexts:
    slbVirtualServerTable.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualServerTable.setDescription("Table of virtual servers. Columnar objects can be modified when the row is 'active'. Rows can be created and destroyed. Entries are added to this table via slbVirtualRowStatus in accordance with the RowStatus convention.")
_SlbVirtualServerTableEntry_Object = MibTableRow
slbVirtualServerTableEntry = _SlbVirtualServerTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1)
)
slbVirtualServerTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbVirtualServerName"),
)
if mibBuilder.loadTexts:
    slbVirtualServerTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualServerTableEntry.setDescription("Information about a particular virtual server served by a particular local SLB entity.")
_SlbVirtualServerName_Type = SlbServerString
_SlbVirtualServerName_Object = MibTableColumn
slbVirtualServerName = _SlbVirtualServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 1),
    _SlbVirtualServerName_Type()
)
slbVirtualServerName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbVirtualServerName.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualServerName.setDescription("The name of the virtual server.")


class _SlbVirtualServerState_Type(SlbVirtualServState):
    """Custom type slbVirtualServerState based on SlbVirtualServState"""
    defaultValue = 1


_SlbVirtualServerState_Type.__name__ = "SlbVirtualServState"
_SlbVirtualServerState_Object = MibTableColumn
slbVirtualServerState = _SlbVirtualServerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 2),
    _SlbVirtualServerState_Type()
)
slbVirtualServerState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualServerState.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualServerState.setDescription("The state of virtual server.")
_SlbVirtualIndex_Type = Unsigned32
_SlbVirtualIndex_Object = MibTableColumn
slbVirtualIndex = _SlbVirtualIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 3),
    _SlbVirtualIndex_Type()
)
slbVirtualIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVirtualIndex.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualIndex.setDescription("The index assigned to a virtual server, used to correlate connections with virtual servers.")


class _SlbVirtualIpAddress_Type(IpAddress):
    """Custom type slbVirtualIpAddress based on IpAddress"""
    defaultHexValue = "00000000"


_SlbVirtualIpAddress_Type.__name__ = "IpAddress"
_SlbVirtualIpAddress_Object = MibTableColumn
slbVirtualIpAddress = _SlbVirtualIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 4),
    _SlbVirtualIpAddress_Type()
)
slbVirtualIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualIpAddress.setDescription("The IP address of this virtual server.")


class _SlbVirtualPort_Type(CiscoPort):
    """Custom type slbVirtualPort based on CiscoPort"""
    defaultValue = 0


_SlbVirtualPort_Type.__name__ = "CiscoPort"
_SlbVirtualPort_Object = MibTableColumn
slbVirtualPort = _SlbVirtualPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 5),
    _SlbVirtualPort_Type()
)
slbVirtualPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualPort.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualPort.setDescription("The port of this virtual server.")


class _SlbVirtualProtocol_Type(CiscoIpProtocol):
    """Custom type slbVirtualProtocol based on CiscoIpProtocol"""
    defaultValue = 0


_SlbVirtualProtocol_Type.__name__ = "CiscoIpProtocol"
_SlbVirtualProtocol_Object = MibTableColumn
slbVirtualProtocol = _SlbVirtualProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 6),
    _SlbVirtualProtocol_Type()
)
slbVirtualProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualProtocol.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualProtocol.setDescription("The protocol for this virtual server.")


class _SlbVirtualService_Type(SlbVirtualService):
    """Custom type slbVirtualService based on SlbVirtualService"""
    defaultValue = 1


_SlbVirtualService_Type.__name__ = "SlbVirtualService"
_SlbVirtualService_Object = MibTableColumn
slbVirtualService = _SlbVirtualService_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 7),
    _SlbVirtualService_Type()
)
slbVirtualService.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualService.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualService.setDescription("The service setting for this virtual server. Setting this to other than 'none' results in an association being formed between clients using this service and this virtual server. Subsequent packets from clients requiring this service will be forwarded to the nominated real server.")


class _SlbVirtualAdvertise_Type(TruthValue):
    """Custom type slbVirtualAdvertise based on TruthValue"""
    defaultValue = 2


_SlbVirtualAdvertise_Type.__name__ = "TruthValue"
_SlbVirtualAdvertise_Object = MibTableColumn
slbVirtualAdvertise = _SlbVirtualAdvertise_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 8),
    _SlbVirtualAdvertise_Type()
)
slbVirtualAdvertise.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualAdvertise.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualAdvertise.setDescription("The setting for virtual address advertising. It is set to 'true' if this virtual server has added a static route to the routing table attracting traffic destined for slbVirtualIpAddress.")


class _SlbVirtualFarmName_Type(SlbServerString):
    """Custom type slbVirtualFarmName based on SlbServerString"""
    defaultValue = OctetString("               ")


_SlbVirtualFarmName_Type.__name__ = "SlbServerString"
_SlbVirtualFarmName_Object = MibTableColumn
slbVirtualFarmName = _SlbVirtualFarmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 9),
    _SlbVirtualFarmName_Type()
)
slbVirtualFarmName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualFarmName.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualFarmName.setDescription("The name of virtual server farm bound to this virtual server.")


class _SlbVirtualDelayTimer_Type(Unsigned32):
    """Custom type slbVirtualDelayTimer based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_SlbVirtualDelayTimer_Type.__name__ = "Unsigned32"
_SlbVirtualDelayTimer_Object = MibTableColumn
slbVirtualDelayTimer = _SlbVirtualDelayTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 10),
    _SlbVirtualDelayTimer_Type()
)
slbVirtualDelayTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualDelayTimer.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualDelayTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    slbVirtualDelayTimer.setDescription("The amount of time this SLB entity will maintain TCP connection context after a connection has terminated.")


class _SlbVirtualIdleTimer_Type(Unsigned32):
    """Custom type slbVirtualIdleTimer based on Unsigned32"""
    defaultValue = 3600

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 65535),
    )


_SlbVirtualIdleTimer_Type.__name__ = "Unsigned32"
_SlbVirtualIdleTimer_Object = MibTableColumn
slbVirtualIdleTimer = _SlbVirtualIdleTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 11),
    _SlbVirtualIdleTimer_Type()
)
slbVirtualIdleTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualIdleTimer.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualIdleTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    slbVirtualIdleTimer.setDescription("The amount of time this SLB entity will maintain connection information in the absence of packet activity for a connection. When the service is configured as 'gtp', this is the amount of time the SLB entity will forward SGSN retries for a SLB session to the same GGSN")


class _SlbVirtualStickyTimer_Type(TimeInterval):
    """Custom type slbVirtualStickyTimer based on TimeInterval"""
    defaultValue = 0


_SlbVirtualStickyTimer_Type.__name__ = "TimeInterval"
_SlbVirtualStickyTimer_Object = MibTableColumn
slbVirtualStickyTimer = _SlbVirtualStickyTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 12),
    _SlbVirtualStickyTimer_Type()
)
slbVirtualStickyTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualStickyTimer.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualStickyTimer.setDescription("The amount of time that a connection's real server is remembered after a connection has terminated.")


class _SlbVirtualStickyGroup_Type(Unsigned32):
    """Custom type slbVirtualStickyGroup based on Unsigned32"""
    defaultValue = 0


_SlbVirtualStickyGroup_Type.__name__ = "Unsigned32"
_SlbVirtualStickyGroup_Object = MibTableColumn
slbVirtualStickyGroup = _SlbVirtualStickyGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 13),
    _SlbVirtualStickyGroup_Type()
)
slbVirtualStickyGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualStickyGroup.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualStickyGroup.setDescription("The group ID associated with the 'sticky group' that this virtual server is placed in. A value of zero indicates that no 'sticky group' is associated with this virtual server.")


class _SlbVirtualSynguardCount_Type(Unsigned32):
    """Custom type slbVirtualSynguardCount based on Unsigned32"""
    defaultValue = 0


_SlbVirtualSynguardCount_Type.__name__ = "Unsigned32"
_SlbVirtualSynguardCount_Object = MibTableColumn
slbVirtualSynguardCount = _SlbVirtualSynguardCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 14),
    _SlbVirtualSynguardCount_Type()
)
slbVirtualSynguardCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualSynguardCount.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualSynguardCount.setDescription("The number of unanswered SYNs that are allowed to be outstanding to this virtual server. After this number is reached, SYNs are dropped depending on the value of slbVirtualSynguardPeriod.")


class _SlbVirtualSynguardPeriod_Type(Unsigned32):
    """Custom type slbVirtualSynguardPeriod based on Unsigned32"""
    defaultValue = 0


_SlbVirtualSynguardPeriod_Type.__name__ = "Unsigned32"
_SlbVirtualSynguardPeriod_Object = MibTableColumn
slbVirtualSynguardPeriod = _SlbVirtualSynguardPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 15),
    _SlbVirtualSynguardPeriod_Type()
)
slbVirtualSynguardPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualSynguardPeriod.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualSynguardPeriod.setUnits("milliseconds")
if mibBuilder.loadTexts:
    slbVirtualSynguardPeriod.setDescription("The interval of time that this virtual server can have outstanding unanswered SYNs. This is used with slbVirtualSynguardCount to limit outstanding SYNs.")
_SlbVirtualRowStatus_Type = RowStatus
_SlbVirtualRowStatus_Object = MibTableColumn
slbVirtualRowStatus = _SlbVirtualRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 16),
    _SlbVirtualRowStatus_Type()
)
slbVirtualRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualRowStatus.setDescription("This object is used by a management station to create or delete the row entry in slbVirtualServerTable following the RowStatus textual convention.")
_SlbVirtualNumberOfConnections_Type = Gauge32
_SlbVirtualNumberOfConnections_Object = MibTableColumn
slbVirtualNumberOfConnections = _SlbVirtualNumberOfConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 17),
    _SlbVirtualNumberOfConnections_Type()
)
slbVirtualNumberOfConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVirtualNumberOfConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualNumberOfConnections.setDescription("The number of currently assigned connections being handled by this virtual server.")
_SlbVirtualTotalConnections_Type = Counter32
_SlbVirtualTotalConnections_Object = MibTableColumn
slbVirtualTotalConnections = _SlbVirtualTotalConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 18),
    _SlbVirtualTotalConnections_Type()
)
slbVirtualTotalConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVirtualTotalConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualTotalConnections.setDescription("The number of assigned connections handled by this virtual server since this server was configured.")
_SlbVirtualHCTotalConnections_Type = Counter64
_SlbVirtualHCTotalConnections_Object = MibTableColumn
slbVirtualHCTotalConnections = _SlbVirtualHCTotalConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 19),
    _SlbVirtualHCTotalConnections_Type()
)
slbVirtualHCTotalConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVirtualHCTotalConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualHCTotalConnections.setDescription("The number of assigned connections handled by this virtual server since this server was configured. This is the 64-bit version of slbVirtualTotalConnections.")


class _SlbVirtualMask_Type(IpAddress):
    """Custom type slbVirtualMask based on IpAddress"""
    defaultHexValue = "FFFFFFFF"


_SlbVirtualMask_Type.__name__ = "IpAddress"
_SlbVirtualMask_Object = MibTableColumn
slbVirtualMask = _SlbVirtualMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 1, 1, 20),
    _SlbVirtualMask_Type()
)
slbVirtualMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualMask.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualMask.setDescription("The IP subnet mask which is applied to the address of this virtual server for traffic filtering.")
_SlbVServerInfoTable_Object = MibTable
slbVServerInfoTable = _SlbVServerInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2)
)
if mibBuilder.loadTexts:
    slbVServerInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerInfoTable.setDescription("This table provides information on virtual servers.")
_SlbVServerInfoTableEntry_Object = MibTableRow
slbVServerInfoTableEntry = _SlbVServerInfoTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1)
)
slbVServerInfoTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbVServerIndex"),
)
if mibBuilder.loadTexts:
    slbVServerInfoTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerInfoTableEntry.setDescription("An entry in virtual server table. An entry gets created when class map is associated with policy map. An entry gets deleted when a class-map is disassociated with the policy-map.")


class _SlbVServerIndex_Type(Unsigned32):
    """Custom type slbVServerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_SlbVServerIndex_Type.__name__ = "Unsigned32"
_SlbVServerIndex_Object = MibTableColumn
slbVServerIndex = _SlbVServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 1),
    _SlbVServerIndex_Type()
)
slbVServerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbVServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerIndex.setDescription("An unique identifier for the virtual server. This value is unique for a combination of class map and a policy map.")
_SlbVServerClassMap_Type = SnmpAdminString
_SlbVServerClassMap_Object = MibTableColumn
slbVServerClassMap = _SlbVServerClassMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 2),
    _SlbVServerClassMap_Type()
)
slbVServerClassMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerClassMap.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerClassMap.setDescription("This object contains the class map in which this virtual server is associated with it. A class-map is used to classify a set of traffic with which actions may be associated.")
_SlbVServerPolicyMap_Type = SnmpAdminString
_SlbVServerPolicyMap_Object = MibTableColumn
slbVServerPolicyMap = _SlbVServerPolicyMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 3),
    _SlbVServerPolicyMap_Type()
)
slbVServerPolicyMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerPolicyMap.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerPolicyMap.setDescription("This object identifies the policy map. A policy-map can be used to identify various policies such as security policies or load balancing policies. A class map can be associated with a policy map.")
_SlbVServerState_Type = SlbVirtualServState
_SlbVServerState_Object = MibTableColumn
slbVServerState = _SlbVServerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 4),
    _SlbVServerState_Type()
)
slbVServerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerState.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerState.setDescription("The state of virtual server.")
_SlbVServerStateChangeDescr_Type = SnmpAdminString
_SlbVServerStateChangeDescr_Object = MibTableColumn
slbVServerStateChangeDescr = _SlbVServerStateChangeDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 5),
    _SlbVServerStateChangeDescr_Type()
)
slbVServerStateChangeDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerStateChangeDescr.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerStateChangeDescr.setDescription("This object contains the descriptive text qualifying the reason for the value in slbVServerState. Examples: OK Policy not configured Server Farm failed Real Server failed.")
_SlbVServerNumberOfConnections_Type = Gauge32
_SlbVServerNumberOfConnections_Object = MibTableColumn
slbVServerNumberOfConnections = _SlbVServerNumberOfConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 6),
    _SlbVServerNumberOfConnections_Type()
)
slbVServerNumberOfConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerNumberOfConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerNumberOfConnections.setDescription("The number of currently assigned connections being handled by this virtual server.")
_SlbVServerTotalConnections_Type = Counter32
_SlbVServerTotalConnections_Object = MibTableColumn
slbVServerTotalConnections = _SlbVServerTotalConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 7),
    _SlbVServerTotalConnections_Type()
)
slbVServerTotalConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerTotalConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerTotalConnections.setDescription("The number of assigned connections handled by this virtual server since this server was configured.")
_SlbVServerDroppedConnections_Type = Counter32
_SlbVServerDroppedConnections_Object = MibTableColumn
slbVServerDroppedConnections = _SlbVServerDroppedConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 8),
    _SlbVServerDroppedConnections_Type()
)
slbVServerDroppedConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerDroppedConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerDroppedConnections.setUnits("connections")
if mibBuilder.loadTexts:
    slbVServerDroppedConnections.setDescription("The total number of connections dropped by this virtual server due to all reasons. Some of the reasons are - when the interface goes down. - when there are no active serverfarm(s)in policy. - when rserver in the serverfarm goes outofservice. - when the virtual server reaches maximum connections. - when the virtual server crosses the connection rate limit. Hence, the value of this object includes counters reported in following objects: -slbVServerMaxConnLimitDropCounts -slbVServerConnRateLimitDropCounts.")
_SlbVServerClientPacketCounts_Type = Counter32
_SlbVServerClientPacketCounts_Object = MibTableColumn
slbVServerClientPacketCounts = _SlbVServerClientPacketCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 9),
    _SlbVServerClientPacketCounts_Type()
)
slbVServerClientPacketCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerClientPacketCounts.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerClientPacketCounts.setUnits("packets")
if mibBuilder.loadTexts:
    slbVServerClientPacketCounts.setDescription("The number of packets sent to virtual server from client. Client is a system which sends requests to the virtual server.")
_SlbVServerPacketCounts_Type = Counter32
_SlbVServerPacketCounts_Object = MibTableColumn
slbVServerPacketCounts = _SlbVServerPacketCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 10),
    _SlbVServerPacketCounts_Type()
)
slbVServerPacketCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerPacketCounts.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerPacketCounts.setUnits("packets")
if mibBuilder.loadTexts:
    slbVServerPacketCounts.setDescription("The number of packets sent to virtual server from real server.")
_SlbVServerClientByteCounts_Type = Counter64
_SlbVServerClientByteCounts_Object = MibTableColumn
slbVServerClientByteCounts = _SlbVServerClientByteCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 11),
    _SlbVServerClientByteCounts_Type()
)
slbVServerClientByteCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerClientByteCounts.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerClientByteCounts.setUnits("bytes")
if mibBuilder.loadTexts:
    slbVServerClientByteCounts.setDescription("The number of bytes sent to virtual server from client. Client is a system which sends requests to the virtual server.")
_SlbVServerByteCounts_Type = Counter64
_SlbVServerByteCounts_Object = MibTableColumn
slbVServerByteCounts = _SlbVServerByteCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 12),
    _SlbVServerByteCounts_Type()
)
slbVServerByteCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerByteCounts.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerByteCounts.setUnits("bytes")
if mibBuilder.loadTexts:
    slbVServerByteCounts.setDescription("The number of bytes sent to virtual-server from real-server.")
_SlbVServerMaxConnLimitDropCounts_Type = Counter32
_SlbVServerMaxConnLimitDropCounts_Object = MibTableColumn
slbVServerMaxConnLimitDropCounts = _SlbVServerMaxConnLimitDropCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 13),
    _SlbVServerMaxConnLimitDropCounts_Type()
)
slbVServerMaxConnLimitDropCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerMaxConnLimitDropCounts.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerMaxConnLimitDropCounts.setUnits("connections")
if mibBuilder.loadTexts:
    slbVServerMaxConnLimitDropCounts.setDescription("The number of connections dropped after virtual-server reached maximum number of connections.")
_SlbVServerConnRateLimitDropCounts_Type = Counter32
_SlbVServerConnRateLimitDropCounts_Object = MibTableColumn
slbVServerConnRateLimitDropCounts = _SlbVServerConnRateLimitDropCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 14),
    _SlbVServerConnRateLimitDropCounts_Type()
)
slbVServerConnRateLimitDropCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerConnRateLimitDropCounts.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerConnRateLimitDropCounts.setUnits("connections")
if mibBuilder.loadTexts:
    slbVServerConnRateLimitDropCounts.setDescription("The number of connections dropped if virtual-server receives more number of connections per second than the configured rate limit.")
_SlbVServerBWRateLimitDropCounts_Type = Counter32
_SlbVServerBWRateLimitDropCounts_Object = MibTableColumn
slbVServerBWRateLimitDropCounts = _SlbVServerBWRateLimitDropCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 15),
    _SlbVServerBWRateLimitDropCounts_Type()
)
slbVServerBWRateLimitDropCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerBWRateLimitDropCounts.setStatus("deprecated")
if mibBuilder.loadTexts:
    slbVServerBWRateLimitDropCounts.setUnits("connections")
if mibBuilder.loadTexts:
    slbVServerBWRateLimitDropCounts.setDescription("The number of connections dropped if accumulated bandwidth in all the connections to virtual-server crosses the configured bandwidth. This object has been deprecated because it doesn't give number of connections dropped but it gives number of bytes dropped. This object has been replaced by slbVServerBandWidthRateLimitDropCounts.")
_SlbVServerBandWidthRateLimitDropCounts_Type = Counter32
_SlbVServerBandWidthRateLimitDropCounts_Object = MibTableColumn
slbVServerBandWidthRateLimitDropCounts = _SlbVServerBandWidthRateLimitDropCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 16),
    _SlbVServerBandWidthRateLimitDropCounts_Type()
)
slbVServerBandWidthRateLimitDropCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerBandWidthRateLimitDropCounts.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerBandWidthRateLimitDropCounts.setUnits("bytes")
if mibBuilder.loadTexts:
    slbVServerBandWidthRateLimitDropCounts.setDescription("The number of bytes dropped if accumulated bandwidth in all the connections to virtual-server crosses the configured bandwidth.")
_SlbVServerL4Decisions_Type = Counter32
_SlbVServerL4Decisions_Object = MibTableColumn
slbVServerL4Decisions = _SlbVServerL4Decisions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 17),
    _SlbVServerL4Decisions_Type()
)
slbVServerL4Decisions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerL4Decisions.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerL4Decisions.setUnits("connections")
if mibBuilder.loadTexts:
    slbVServerL4Decisions.setDescription("The number of layer4 loadbalance decisions made by this virtual server.")
_SlbVServerL7Decisions_Type = Counter32
_SlbVServerL7Decisions_Object = MibTableColumn
slbVServerL7Decisions = _SlbVServerL7Decisions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 18),
    _SlbVServerL7Decisions_Type()
)
slbVServerL7Decisions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerL7Decisions.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerL7Decisions.setUnits("connections")
if mibBuilder.loadTexts:
    slbVServerL7Decisions.setDescription("The total number of layer7 loadbalance decisions made by this virtual server.")
_SlbVServerEstablishedConnections_Type = Gauge32
_SlbVServerEstablishedConnections_Object = MibTableColumn
slbVServerEstablishedConnections = _SlbVServerEstablishedConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 2, 1, 19),
    _SlbVServerEstablishedConnections_Type()
)
slbVServerEstablishedConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbVServerEstablishedConnections.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerEstablishedConnections.setUnits("connections")
if mibBuilder.loadTexts:
    slbVServerEstablishedConnections.setDescription("The total number of successfully established connections to this virtual server.")
_SlbVServerIPTable_Object = MibTable
slbVServerIPTable = _SlbVServerIPTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 3)
)
if mibBuilder.loadTexts:
    slbVServerIPTable.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerIPTable.setDescription("This table contains the IP Addresses configured for virtual servers. A virtual server can have more than one IP Address configured in it.")
_SlbVServerIPTableEntry_Object = MibTableRow
slbVServerIPTableEntry = _SlbVServerIPTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 3, 1)
)
slbVServerIPTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbVServerIndex"),
    (0, "CISCO-SLB-MIB", "slbVServerObjectIndex"),
)
if mibBuilder.loadTexts:
    slbVServerIPTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerIPTableEntry.setDescription("An entry in the virtual server IP table. Each entry contains virtual server attributes that are used for server loadbalancing decisions.")


class _SlbVServerObjectIndex_Type(Unsigned32):
    """Custom type slbVServerObjectIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_SlbVServerObjectIndex_Type.__name__ = "Unsigned32"
_SlbVServerObjectIndex_Object = MibTableColumn
slbVServerObjectIndex = _SlbVServerObjectIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 3, 1, 1),
    _SlbVServerObjectIndex_Type()
)
slbVServerObjectIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbVServerObjectIndex.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerObjectIndex.setDescription("The index identifying an entry applicable to the same virtual server identified by slbVServerIndex.")


class _SlbVServerIpAddressType_Type(InetAddressType):
    """Custom type slbVServerIpAddressType based on InetAddressType"""
    defaultValue = 1


_SlbVServerIpAddressType_Type.__name__ = "InetAddressType"
_SlbVServerIpAddressType_Object = MibTableColumn
slbVServerIpAddressType = _SlbVServerIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 3, 1, 2),
    _SlbVServerIpAddressType_Type()
)
slbVServerIpAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVServerIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerIpAddressType.setDescription("The type of IP address configured in slbVServerIpAddress.")
_SlbVServerIpAddress_Type = InetAddress
_SlbVServerIpAddress_Object = MibTableColumn
slbVServerIpAddress = _SlbVServerIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 3, 1, 3),
    _SlbVServerIpAddress_Type()
)
slbVServerIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVServerIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerIpAddress.setDescription("The IP address of the virtual server. The type of IP address is provided in slbVServerIpAddressType.")


class _SlbVServerIpMask_Type(InetAddressPrefixLength):
    """Custom type slbVServerIpMask based on InetAddressPrefixLength"""
    defaultValue = 0


_SlbVServerIpMask_Type.__name__ = "InetAddressPrefixLength"
_SlbVServerIpMask_Object = MibTableColumn
slbVServerIpMask = _SlbVServerIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 3, 1, 4),
    _SlbVServerIpMask_Type()
)
slbVServerIpMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVServerIpMask.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerIpMask.setDescription("This object is subnet mask for the slbVServerIpAddress. The IP subnet mask is applied to the address of this virtual server for traffic filtering. The value 0 is used to specifiy that the address mask of the virtual server is unknown or not used.")
_SlbVServerProtocol_Type = CiscoIpProtocol
_SlbVServerProtocol_Object = MibTableColumn
slbVServerProtocol = _SlbVServerProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 3, 1, 5),
    _SlbVServerProtocol_Type()
)
slbVServerProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVServerProtocol.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerProtocol.setDescription("The protocol for the virtual server IP address.")


class _SlbVServerPortLow_Type(InetPortNumber):
    """Custom type slbVServerPortLow based on InetPortNumber"""
    defaultValue = 0


_SlbVServerPortLow_Type.__name__ = "InetPortNumber"
_SlbVServerPortLow_Object = MibTableColumn
slbVServerPortLow = _SlbVServerPortLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 3, 1, 6),
    _SlbVServerPortLow_Type()
)
slbVServerPortLow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVServerPortLow.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerPortLow.setDescription("This object identifies the port number of the virtual server that is used in loadbalancing decisions. This has to be less than or equal to slbVServerPortHigh.")


class _SlbVServerPortHigh_Type(InetPortNumber):
    """Custom type slbVServerPortHigh based on InetPortNumber"""
    defaultValue = 0


_SlbVServerPortHigh_Type.__name__ = "InetPortNumber"
_SlbVServerPortHigh_Object = MibTableColumn
slbVServerPortHigh = _SlbVServerPortHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 3, 1, 7),
    _SlbVServerPortHigh_Type()
)
slbVServerPortHigh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVServerPortHigh.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerPortHigh.setDescription("This object identifies the upper bound of the port number of the virtual server that is used in loadbalancing decisions. This has to be greater than or equal to slbVServerPortLow.")


class _SlbVServerStorageType_Type(StorageType):
    """Custom type slbVServerStorageType based on StorageType"""
    defaultValue = 2


_SlbVServerStorageType_Type.__name__ = "StorageType"
_SlbVServerStorageType_Object = MibTableColumn
slbVServerStorageType = _SlbVServerStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 3, 1, 8),
    _SlbVServerStorageType_Type()
)
slbVServerStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVServerStorageType.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerStorageType.setDescription("The storage type for this conceptual row.")
_SlbVServerRowStatus_Type = RowStatus
_SlbVServerRowStatus_Object = MibTableColumn
slbVServerRowStatus = _SlbVServerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 4, 3, 1, 9),
    _SlbVServerRowStatus_Type()
)
slbVServerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVServerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    slbVServerRowStatus.setDescription("This object is used to create/delete entries in this table.")
_SlbConnections_ObjectIdentity = ObjectIdentity
slbConnections = _SlbConnections_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5)
)
_SlbConnectionTable_Object = MibTable
slbConnectionTable = _SlbConnectionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1)
)
if mibBuilder.loadTexts:
    slbConnectionTable.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionTable.setDescription("Table of connections being load-balanced by SLB.")
_SlbConnectionTableEntry_Object = MibTableRow
slbConnectionTableEntry = _SlbConnectionTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1, 1)
)
slbConnectionTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbConnectionIndex"),
    (0, "CISCO-SLB-MIB", "slbConnectionVirtualIpAddress"),
    (0, "CISCO-SLB-MIB", "slbConnectionVirtualPort"),
    (0, "CISCO-SLB-MIB", "slbConnectionProtocol"),
    (0, "CISCO-SLB-MIB", "slbConnectionClientIpAddr"),
    (0, "CISCO-SLB-MIB", "slbConnectionClientPort"),
)
if mibBuilder.loadTexts:
    slbConnectionTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionTableEntry.setDescription("A list of attributes for a particular SLB connection.")
_SlbConnectionIndex_Type = Unsigned32
_SlbConnectionIndex_Object = MibTableColumn
slbConnectionIndex = _SlbConnectionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1, 1, 1),
    _SlbConnectionIndex_Type()
)
slbConnectionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbConnectionIndex.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionIndex.setDescription("The index to internal structures for the connection.")
_SlbConnectionVirtualIpAddress_Type = IpAddress
_SlbConnectionVirtualIpAddress_Object = MibTableColumn
slbConnectionVirtualIpAddress = _SlbConnectionVirtualIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1, 1, 2),
    _SlbConnectionVirtualIpAddress_Type()
)
slbConnectionVirtualIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbConnectionVirtualIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionVirtualIpAddress.setDescription("The IP address of the virtual server.")
_SlbConnectionVirtualPort_Type = CiscoPort
_SlbConnectionVirtualPort_Object = MibTableColumn
slbConnectionVirtualPort = _SlbConnectionVirtualPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1, 1, 3),
    _SlbConnectionVirtualPort_Type()
)
slbConnectionVirtualPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbConnectionVirtualPort.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionVirtualPort.setDescription("The port of the virtual server.")
_SlbConnectionProtocol_Type = CiscoIpProtocol
_SlbConnectionProtocol_Object = MibTableColumn
slbConnectionProtocol = _SlbConnectionProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1, 1, 4),
    _SlbConnectionProtocol_Type()
)
slbConnectionProtocol.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbConnectionProtocol.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionProtocol.setDescription("The connection protocol.")
_SlbConnectionClientIpAddr_Type = IpAddress
_SlbConnectionClientIpAddr_Object = MibTableColumn
slbConnectionClientIpAddr = _SlbConnectionClientIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1, 1, 5),
    _SlbConnectionClientIpAddr_Type()
)
slbConnectionClientIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbConnectionClientIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionClientIpAddr.setDescription("The client IP address.")
_SlbConnectionClientPort_Type = CiscoPort
_SlbConnectionClientPort_Object = MibTableColumn
slbConnectionClientPort = _SlbConnectionClientPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1, 1, 6),
    _SlbConnectionClientPort_Type()
)
slbConnectionClientPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbConnectionClientPort.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionClientPort.setDescription("The client port.")
_SlbConnectionState_Type = SlbConnectionState
_SlbConnectionState_Object = MibTableColumn
slbConnectionState = _SlbConnectionState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1, 1, 7),
    _SlbConnectionState_Type()
)
slbConnectionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbConnectionState.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionState.setDescription("The current state of this connection.")
_SlbConnectionRealIpAddr_Type = IpAddress
_SlbConnectionRealIpAddr_Object = MibTableColumn
slbConnectionRealIpAddr = _SlbConnectionRealIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1, 1, 8),
    _SlbConnectionRealIpAddr_Type()
)
slbConnectionRealIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbConnectionRealIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionRealIpAddr.setDescription("The IP Address of the real server to which this client is being load-balanced.")
_SlbConnectionServerPort_Type = CiscoPort
_SlbConnectionServerPort_Object = MibTableColumn
slbConnectionServerPort = _SlbConnectionServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1, 1, 9),
    _SlbConnectionServerPort_Type()
)
slbConnectionServerPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbConnectionServerPort.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionServerPort.setDescription("The port number at the real server to which this client is being load-balanced.")
_SlbConnectionNumCacheEntries_Type = Gauge32
_SlbConnectionNumCacheEntries_Object = MibTableColumn
slbConnectionNumCacheEntries = _SlbConnectionNumCacheEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1, 1, 10),
    _SlbConnectionNumCacheEntries_Type()
)
slbConnectionNumCacheEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbConnectionNumCacheEntries.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionNumCacheEntries.setDescription("The number of netflow cache entries for this connection. An entry for a terminated connection cannot be deleted while this number is non-zero.")
_SlbConnectionSynCount_Type = Counter32
_SlbConnectionSynCount_Object = MibTableColumn
slbConnectionSynCount = _SlbConnectionSynCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 5, 1, 1, 11),
    _SlbConnectionSynCount_Type()
)
slbConnectionSynCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbConnectionSynCount.setStatus("current")
if mibBuilder.loadTexts:
    slbConnectionSynCount.setDescription("The number of SYNs seen from client.")
_SlbVirtualClients_ObjectIdentity = ObjectIdentity
slbVirtualClients = _SlbVirtualClients_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 6)
)
_SlbVirtualClientTable_Object = MibTable
slbVirtualClientTable = _SlbVirtualClientTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 6, 1)
)
if mibBuilder.loadTexts:
    slbVirtualClientTable.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualClientTable.setDescription("Table of virtual clients for a particular virtual server. Columnar objects can be modified when the row is 'active'. Entries are added to this table via slbVirtualClientRowStatus in accordance with the RowStatus convention.")
_SlbVirtualClientTableEntry_Object = MibTableRow
slbVirtualClientTableEntry = _SlbVirtualClientTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 6, 1, 1)
)
slbVirtualClientTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbVirtualServerName"),
    (0, "CISCO-SLB-MIB", "slbVirtualClientIpAddress"),
    (0, "CISCO-SLB-MIB", "slbVirtualClientMask"),
)
if mibBuilder.loadTexts:
    slbVirtualClientTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualClientTableEntry.setDescription("Information about a particular client range for a virtual server served by a particular local SLB entity. If client ranges overlap, the entry with the longest match will be used.")
_SlbVirtualClientIpAddress_Type = IpAddress
_SlbVirtualClientIpAddress_Object = MibTableColumn
slbVirtualClientIpAddress = _SlbVirtualClientIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 6, 1, 1, 1),
    _SlbVirtualClientIpAddress_Type()
)
slbVirtualClientIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbVirtualClientIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualClientIpAddress.setDescription("The IP address of the client. It is used along with the slbVirtualClientMask to represent subsets of client traffic being handled by the particular virtual server.")
_SlbVirtualClientMask_Type = IpAddress
_SlbVirtualClientMask_Object = MibTableColumn
slbVirtualClientMask = _SlbVirtualClientMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 6, 1, 1, 2),
    _SlbVirtualClientMask_Type()
)
slbVirtualClientMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbVirtualClientMask.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualClientMask.setDescription("The general purpose mask of the client. It is used along with the slbVirtualClientIpAddress to represent subsets of client traffic being handled by the particular virtual server.")


class _SlbVirtualClientExclude_Type(TruthValue):
    """Custom type slbVirtualClientExclude based on TruthValue"""
    defaultValue = 2


_SlbVirtualClientExclude_Type.__name__ = "TruthValue"
_SlbVirtualClientExclude_Object = MibTableColumn
slbVirtualClientExclude = _SlbVirtualClientExclude_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 6, 1, 1, 3),
    _SlbVirtualClientExclude_Type()
)
slbVirtualClientExclude.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualClientExclude.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualClientExclude.setDescription("The truth value that determines if the client range should be included or excluded on the virtual server.")
_SlbVirtualClientRowStatus_Type = RowStatus
_SlbVirtualClientRowStatus_Object = MibTableColumn
slbVirtualClientRowStatus = _SlbVirtualClientRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 6, 1, 1, 4),
    _SlbVirtualClientRowStatus_Type()
)
slbVirtualClientRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbVirtualClientRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    slbVirtualClientRowStatus.setDescription("The row status is used by a management station to create or delete the row entry in slbVirtualClientTable following the RowStatus textual convention.")
_SlbStickyObjects_ObjectIdentity = ObjectIdentity
slbStickyObjects = _SlbStickyObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 7)
)
_SlbStickyObjectTable_Object = MibTable
slbStickyObjectTable = _SlbStickyObjectTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 7, 1)
)
if mibBuilder.loadTexts:
    slbStickyObjectTable.setStatus("current")
if mibBuilder.loadTexts:
    slbStickyObjectTable.setDescription("Table of sticky objects. Sticky objects allow related connections to be sent to the same real server on a per client basis. Sticky objects are useful for FTP and SSL connections. Columnar objects can be modified when the row is 'active'. Entries are added to this table via slbStickyObjectRowStatus in accordance with the RowStatus convention.")
_SlbStickyObjectTableEntry_Object = MibTableRow
slbStickyObjectTableEntry = _SlbStickyObjectTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 7, 1, 1)
)
slbStickyObjectTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbStickyObjectGroupId"),
    (0, "CISCO-SLB-MIB", "slbStickyObjectClientIpAddress"),
)
if mibBuilder.loadTexts:
    slbStickyObjectTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbStickyObjectTableEntry.setDescription("Information about a particular sticky object for clients at a particular IP address served by a particular local SLB entity.")


class _SlbStickyObjectGroupId_Type(Unsigned32):
    """Custom type slbStickyObjectGroupId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_SlbStickyObjectGroupId_Type.__name__ = "Unsigned32"
_SlbStickyObjectGroupId_Object = MibTableColumn
slbStickyObjectGroupId = _SlbStickyObjectGroupId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 7, 1, 1, 1),
    _SlbStickyObjectGroupId_Type()
)
slbStickyObjectGroupId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbStickyObjectGroupId.setStatus("current")
if mibBuilder.loadTexts:
    slbStickyObjectGroupId.setDescription("The group ID for this sticky object.")
_SlbStickyObjectClientIpAddress_Type = IpAddress
_SlbStickyObjectClientIpAddress_Object = MibTableColumn
slbStickyObjectClientIpAddress = _SlbStickyObjectClientIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 7, 1, 1, 2),
    _SlbStickyObjectClientIpAddress_Type()
)
slbStickyObjectClientIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbStickyObjectClientIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    slbStickyObjectClientIpAddress.setDescription("The client IP address with which this object is associated.")


class _SlbStickyObjectRealIpAddress_Type(IpAddress):
    """Custom type slbStickyObjectRealIpAddress based on IpAddress"""
    defaultHexValue = "00000000"


_SlbStickyObjectRealIpAddress_Type.__name__ = "IpAddress"
_SlbStickyObjectRealIpAddress_Object = MibTableColumn
slbStickyObjectRealIpAddress = _SlbStickyObjectRealIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 7, 1, 1, 3),
    _SlbStickyObjectRealIpAddress_Type()
)
slbStickyObjectRealIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbStickyObjectRealIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    slbStickyObjectRealIpAddress.setDescription("The real server IP address selected for all clients bound to this sticky object.")
_SlbStickyObjectConnectionCount_Type = Gauge32
_SlbStickyObjectConnectionCount_Object = MibTableColumn
slbStickyObjectConnectionCount = _SlbStickyObjectConnectionCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 7, 1, 1, 4),
    _SlbStickyObjectConnectionCount_Type()
)
slbStickyObjectConnectionCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStickyObjectConnectionCount.setStatus("current")
if mibBuilder.loadTexts:
    slbStickyObjectConnectionCount.setDescription("The number of connections currently associated with this sticky object.")
_SlbStickyObjectFtpControlCount_Type = Gauge32
_SlbStickyObjectFtpControlCount_Object = MibTableColumn
slbStickyObjectFtpControlCount = _SlbStickyObjectFtpControlCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 7, 1, 1, 5),
    _SlbStickyObjectFtpControlCount_Type()
)
slbStickyObjectFtpControlCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbStickyObjectFtpControlCount.setStatus("current")
if mibBuilder.loadTexts:
    slbStickyObjectFtpControlCount.setDescription("The number of FTP control connections currently associated with this sticky object.")
_SlbStickyObjectRowStatus_Type = RowStatus
_SlbStickyObjectRowStatus_Object = MibTableColumn
slbStickyObjectRowStatus = _SlbStickyObjectRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 7, 1, 1, 6),
    _SlbStickyObjectRowStatus_Type()
)
slbStickyObjectRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbStickyObjectRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    slbStickyObjectRowStatus.setDescription("The row status is used by a management station to create or delete the row entry in slbStickyObjectTable following the RowStatus textual convention.")
_SlbNotificationObjects_ObjectIdentity = ObjectIdentity
slbNotificationObjects = _SlbNotificationObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 8)
)


class _CSlbVirtStateChangeNotifEnabled_Type(TruthValue):
    """Custom type cSlbVirtStateChangeNotifEnabled based on TruthValue"""
    defaultValue = 2


_CSlbVirtStateChangeNotifEnabled_Type.__name__ = "TruthValue"
_CSlbVirtStateChangeNotifEnabled_Object = MibScalar
cSlbVirtStateChangeNotifEnabled = _CSlbVirtStateChangeNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 8, 1),
    _CSlbVirtStateChangeNotifEnabled_Type()
)
cSlbVirtStateChangeNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSlbVirtStateChangeNotifEnabled.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSlbVirtStateChangeNotifEnabled.setDescription("The virtual server notification truth value. 'true' Indicates that ciscoSlbVirtualStateChange notification is to be generated when the state changes. That is, the notification generation is enabled. 'false' Indicates that ciscoSlbVirtualStateChange notification generation is disabled.")


class _CSlbRealStateChangeNotifEnabled_Type(TruthValue):
    """Custom type cSlbRealStateChangeNotifEnabled based on TruthValue"""
    defaultValue = 2


_CSlbRealStateChangeNotifEnabled_Type.__name__ = "TruthValue"
_CSlbRealStateChangeNotifEnabled_Object = MibScalar
cSlbRealStateChangeNotifEnabled = _CSlbRealStateChangeNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 8, 2),
    _CSlbRealStateChangeNotifEnabled_Type()
)
cSlbRealStateChangeNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSlbRealStateChangeNotifEnabled.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSlbRealStateChangeNotifEnabled.setDescription("The real server notification truth value. 'true' Indicates that ciscoSlbRealStateChange notification is to be generated when the state changes. That is, the notification generation is enabled. 'false' Indicates that ciscoSlbRealStateChange notification generation is disabled.")


class _CSlbVServerStateChangeNotifEnabled_Type(TruthValue):
    """Custom type cSlbVServerStateChangeNotifEnabled based on TruthValue"""
    defaultValue = 2


_CSlbVServerStateChangeNotifEnabled_Type.__name__ = "TruthValue"
_CSlbVServerStateChangeNotifEnabled_Object = MibScalar
cSlbVServerStateChangeNotifEnabled = _CSlbVServerStateChangeNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 8, 3),
    _CSlbVServerStateChangeNotifEnabled_Type()
)
cSlbVServerStateChangeNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSlbVServerStateChangeNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cSlbVServerStateChangeNotifEnabled.setDescription("The virtual server notification truth value. This object controls the generation of following notifications: ciscoSlbVServerStateChange ciscoSlbVServerVIPStateChange 'true' Indicates whether notification is to be generated when the state changes. That is, the notification generation is enabled. 'false' Indicates notification should not be generated. That is, the notification generation is disabled.")


class _CSlbVirtualServerStateChangeNotifEnabled_Type(TruthValue):
    """Custom type cSlbVirtualServerStateChangeNotifEnabled based on TruthValue"""
    defaultValue = 2


_CSlbVirtualServerStateChangeNotifEnabled_Type.__name__ = "TruthValue"
_CSlbVirtualServerStateChangeNotifEnabled_Object = MibScalar
cSlbVirtualServerStateChangeNotifEnabled = _CSlbVirtualServerStateChangeNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 8, 4),
    _CSlbVirtualServerStateChangeNotifEnabled_Type()
)
cSlbVirtualServerStateChangeNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSlbVirtualServerStateChangeNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cSlbVirtualServerStateChangeNotifEnabled.setDescription("The virtual server notification truth value. 'true' Indicates that ciscoSlbVirtualServerStateChange notification is to be generated when the state changes. That is, the notification generation is enabled. 'false' Indicates that ciscoSlbVirtualServerStateChange notification generation is disabled.")


class _CSlbRealServerStateChangeNotifEnabled_Type(TruthValue):
    """Custom type cSlbRealServerStateChangeNotifEnabled based on TruthValue"""
    defaultValue = 2


_CSlbRealServerStateChangeNotifEnabled_Type.__name__ = "TruthValue"
_CSlbRealServerStateChangeNotifEnabled_Object = MibScalar
cSlbRealServerStateChangeNotifEnabled = _CSlbRealServerStateChangeNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 8, 5),
    _CSlbRealServerStateChangeNotifEnabled_Type()
)
cSlbRealServerStateChangeNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSlbRealServerStateChangeNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cSlbRealServerStateChangeNotifEnabled.setDescription("The real server notification truth value. 'true' Indicates that ciscoSlbRealServerStateChange notification is to be generated when the state changes. That is, the notification generation is enabled. 'false' Indicates that ciscoSlbRealServerStateChange notification generation is disabled.")


class _SlbInetAddressType_Type(InetAddressType):
    """Custom type slbInetAddressType based on InetAddressType"""
    defaultValue = 1


_SlbInetAddressType_Type.__name__ = "InetAddressType"
_SlbInetAddressType_Object = MibScalar
slbInetAddressType = _SlbInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 8, 6),
    _SlbInetAddressType_Type()
)
slbInetAddressType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    slbInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    slbInetAddressType.setDescription("The type of IP address configured in slbInetAddress.")
_SlbInetAddress_Type = InetAddress
_SlbInetAddress_Object = MibScalar
slbInetAddress = _SlbInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 8, 7),
    _SlbInetAddress_Type()
)
slbInetAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    slbInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    slbInetAddress.setDescription("This object contains IP address of slb object. Slb object can be a real server identified by slbRealIpAddress or virtual server identified by slbVirtualServerName. The type of Ip address is provided in slbInetAddressType.")
_SlbName_Type = SlbServerString
_SlbName_Object = MibScalar
slbName = _SlbName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 8, 8),
    _SlbName_Type()
)
slbName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    slbName.setStatus("current")
if mibBuilder.loadTexts:
    slbName.setDescription("This object contains the name of slb object. Slb object can be a real server identified by slbRealIpAddress or virtual server identified by slbVirtualServerName.")
_SlbPort_Type = CiscoPort
_SlbPort_Object = MibScalar
slbPort = _SlbPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 8, 9),
    _SlbPort_Type()
)
slbPort.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    slbPort.setStatus("current")
if mibBuilder.loadTexts:
    slbPort.setDescription("This object contains port value of slb object. Slb object can be a real server identified by slbRealIpAddress or virtual server identified by slbVirtualServerName.")
_SlbDfpPassword_ObjectIdentity = ObjectIdentity
slbDfpPassword = _SlbDfpPassword_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 9)
)
_SlbDfpPasswordTable_Object = MibTable
slbDfpPasswordTable = _SlbDfpPasswordTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 9, 1)
)
if mibBuilder.loadTexts:
    slbDfpPasswordTable.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpPasswordTable.setDescription("A table of password values which a local Server Load Balancing Manager uses so that it can communicate with remote DFP agents. Entries are added to this table via slbDfpPasswordRowStatus in accordance with the RowStatus convention. Columnar objects can be modified when in row is 'active'. Rows can be created and destroyed.")
_SlbDfpPasswordTableEntry_Object = MibTableRow
slbDfpPasswordTableEntry = _SlbDfpPasswordTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 9, 1, 1)
)
slbDfpPasswordTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
)
if mibBuilder.loadTexts:
    slbDfpPasswordTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpPasswordTableEntry.setDescription("An entry in this table represents the password used by a particular DFP manager (identified by slbEntity) when it exchanges messages with DFP agents.")


class _SlbDfpPasswordPending_Type(SlbPasswordString):
    """Custom type slbDfpPasswordPending based on SlbPasswordString"""
    defaultValue = OctetString("")


_SlbDfpPasswordPending_Type.__name__ = "SlbPasswordString"
_SlbDfpPasswordPending_Object = MibTableColumn
slbDfpPasswordPending = _SlbDfpPasswordPending_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 9, 1, 1, 1),
    _SlbDfpPasswordPending_Type()
)
slbDfpPasswordPending.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbDfpPasswordPending.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpPasswordPending.setDescription("The pending password which will be used by DFP for MD5 authentication within password timeout ticks. When read, this object returns a zero-length string and writing a zero-length string unsets the password. If this object is modified twice within the time interval given by slbDfpPasswordTimeout, the password and timeout of the first modification are forgotten and replaced by the password and timeout of the second.")


class _SlbDfpPasswordTimeout_Type(TimeInterval):
    """Custom type slbDfpPasswordTimeout based on TimeInterval"""
    defaultValue = 0


_SlbDfpPasswordTimeout_Type.__name__ = "TimeInterval"
_SlbDfpPasswordTimeout_Object = MibTableColumn
slbDfpPasswordTimeout = _SlbDfpPasswordTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 9, 1, 1, 2),
    _SlbDfpPasswordTimeout_Type()
)
slbDfpPasswordTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbDfpPasswordTimeout.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpPasswordTimeout.setDescription("The time interval between the setting of the pending password and the removal of the current password.")
_SlbDfpPasswordRowStatus_Type = RowStatus
_SlbDfpPasswordRowStatus_Object = MibTableColumn
slbDfpPasswordRowStatus = _SlbDfpPasswordRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 9, 1, 1, 3),
    _SlbDfpPasswordRowStatus_Type()
)
slbDfpPasswordRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbDfpPasswordRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpPasswordRowStatus.setDescription("The object is used by a management station to create or delete the row entry in slbDfpPasswordTable following the RowStatus textual convention.")
_SlbDfpAgents_ObjectIdentity = ObjectIdentity
slbDfpAgents = _SlbDfpAgents_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 10)
)
_SlbDfpAgentTable_Object = MibTable
slbDfpAgentTable = _SlbDfpAgentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 10, 1)
)
if mibBuilder.loadTexts:
    slbDfpAgentTable.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpAgentTable.setDescription("A table of remote DFP agents with which the local DFP managers communicate. Rows can be created and destroyed. Columnar objects can be modified when the row is 'active'. Entries are added to this table via slbDfpAgentRowStatus in accordance with the RowStatus convention.")
_SlbDfpAgentTableEntry_Object = MibTableRow
slbDfpAgentTableEntry = _SlbDfpAgentTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 10, 1, 1)
)
slbDfpAgentTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbDfpAgentIpAddress"),
    (0, "CISCO-SLB-MIB", "slbDfpAgentPort"),
)
if mibBuilder.loadTexts:
    slbDfpAgentTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpAgentTableEntry.setDescription("Information about the communication between a local DFP manager and a particular remote DFP agent.")
_SlbDfpAgentIpAddress_Type = IpAddress
_SlbDfpAgentIpAddress_Object = MibTableColumn
slbDfpAgentIpAddress = _SlbDfpAgentIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 10, 1, 1, 1),
    _SlbDfpAgentIpAddress_Type()
)
slbDfpAgentIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbDfpAgentIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpAgentIpAddress.setDescription("The DFP agent's IP address.")
_SlbDfpAgentPort_Type = CiscoPort
_SlbDfpAgentPort_Object = MibTableColumn
slbDfpAgentPort = _SlbDfpAgentPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 10, 1, 1, 2),
    _SlbDfpAgentPort_Type()
)
slbDfpAgentPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbDfpAgentPort.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpAgentPort.setDescription("The DFP agent's port.")
_SlbDfpAgentState_Type = SlbDfpAgentState
_SlbDfpAgentState_Object = MibTableColumn
slbDfpAgentState = _SlbDfpAgentState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 10, 1, 1, 3),
    _SlbDfpAgentState_Type()
)
slbDfpAgentState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbDfpAgentState.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpAgentState.setDescription("The state of the DFP agent.")
_SlbDfpAgentTimeout_Type = TimeInterval
_SlbDfpAgentTimeout_Object = MibTableColumn
slbDfpAgentTimeout = _SlbDfpAgentTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 10, 1, 1, 4),
    _SlbDfpAgentTimeout_Type()
)
slbDfpAgentTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbDfpAgentTimeout.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpAgentTimeout.setDescription("Time interval during which the agent must send at least one message to the manager.")


class _SlbDfpAgentRetryCount_Type(Unsigned32):
    """Custom type slbDfpAgentRetryCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_SlbDfpAgentRetryCount_Type.__name__ = "Unsigned32"
_SlbDfpAgentRetryCount_Object = MibTableColumn
slbDfpAgentRetryCount = _SlbDfpAgentRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 10, 1, 1, 5),
    _SlbDfpAgentRetryCount_Type()
)
slbDfpAgentRetryCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbDfpAgentRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpAgentRetryCount.setDescription("The number of times the manager will attempt to re-establish a connection with the agent. If this value is exceeded, the agent is placed in 'failed' state, and the manager does not attempt to re-establish a connection with the agent.")
_SlbDfpAgentInterval_Type = TimeInterval
_SlbDfpAgentInterval_Object = MibTableColumn
slbDfpAgentInterval = _SlbDfpAgentInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 10, 1, 1, 6),
    _SlbDfpAgentInterval_Type()
)
slbDfpAgentInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbDfpAgentInterval.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpAgentInterval.setDescription("Time interval before SLB retries connecting to a DFP agent.")
_SlbDfpAgentRowStatus_Type = RowStatus
_SlbDfpAgentRowStatus_Object = MibTableColumn
slbDfpAgentRowStatus = _SlbDfpAgentRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 10, 1, 1, 7),
    _SlbDfpAgentRowStatus_Type()
)
slbDfpAgentRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbDfpAgentRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpAgentRowStatus.setDescription("The row status is used by a management station to create or delete the row entry in slbDfpAgentTable following the RowStatus textual convention.")
_SlbDfpReal_ObjectIdentity = ObjectIdentity
slbDfpReal = _SlbDfpReal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 11)
)
_SlbDfpRealTable_Object = MibTable
slbDfpRealTable = _SlbDfpRealTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 11, 1)
)
if mibBuilder.loadTexts:
    slbDfpRealTable.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpRealTable.setDescription("A table containing information about Real Servers obtained through communications between local DFP manager and remote DFP agents. Rows can be created and destroyed. Columnar objects can be modified when the row is 'active'. Entries are added to this table via slbDfpRowStatus in accordance with the RowStatus convention.")
_SlbDfpRealTableEntry_Object = MibTableRow
slbDfpRealTableEntry = _SlbDfpRealTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 11, 1, 1)
)
slbDfpRealTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbDfpRealIpAddress"),
    (0, "CISCO-SLB-MIB", "slbDfpRealProtocol"),
    (0, "CISCO-SLB-MIB", "slbDfpRealPort"),
    (0, "CISCO-SLB-MIB", "slbDfpRealBindId"),
)
if mibBuilder.loadTexts:
    slbDfpRealTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpRealTableEntry.setDescription("Information about a particular real server, within one or more server farms (identified with 'bindId'), reported by a DFP agent for a particular local SLB entity. The real servers are identified by finding rows in slbServerFarmTable for which slbServerFarmBindId matches slbDfpRealBindId. For each identified server farm, extract the slbServerFarmName and use this value together with slbDfpRealIpAddress and slbDfpRealPort to identify the row in slbRealTable.")
_SlbDfpRealIpAddress_Type = IpAddress
_SlbDfpRealIpAddress_Object = MibTableColumn
slbDfpRealIpAddress = _SlbDfpRealIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 11, 1, 1, 1),
    _SlbDfpRealIpAddress_Type()
)
slbDfpRealIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbDfpRealIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpRealIpAddress.setDescription("The DFP agent's IP address")
_SlbDfpRealProtocol_Type = CiscoIpProtocol
_SlbDfpRealProtocol_Object = MibTableColumn
slbDfpRealProtocol = _SlbDfpRealProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 11, 1, 1, 2),
    _SlbDfpRealProtocol_Type()
)
slbDfpRealProtocol.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbDfpRealProtocol.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpRealProtocol.setDescription("The protocol of the real server.")
_SlbDfpRealPort_Type = CiscoPort
_SlbDfpRealPort_Object = MibTableColumn
slbDfpRealPort = _SlbDfpRealPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 11, 1, 1, 3),
    _SlbDfpRealPort_Type()
)
slbDfpRealPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbDfpRealPort.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpRealPort.setDescription("The port number of the real server.")
_SlbDfpRealBindId_Type = Unsigned32
_SlbDfpRealBindId_Object = MibTableColumn
slbDfpRealBindId = _SlbDfpRealBindId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 11, 1, 1, 4),
    _SlbDfpRealBindId_Type()
)
slbDfpRealBindId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbDfpRealBindId.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpRealBindId.setDescription("The Bind ID identifies one or more server farms to which the real server belongs. The real servers are identified by finding rows in slbServerFarmTable for which slbServerFarmBindId matches slbDfpRealBindId. For each identified server farm, extract the slbServerFarmName and use this value together with slbDfpRealIpAddress and slbDfpRealPort to identify the row in slbRealTable.")


class _SlbDfpRealWeight_Type(Unsigned32):
    """Custom type slbDfpRealWeight based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_SlbDfpRealWeight_Type.__name__ = "Unsigned32"
_SlbDfpRealWeight_Object = MibTableColumn
slbDfpRealWeight = _SlbDfpRealWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 11, 1, 1, 5),
    _SlbDfpRealWeight_Type()
)
slbDfpRealWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbDfpRealWeight.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpRealWeight.setDescription("The weight of the real server reported from a DFP agent. The weight represents a relative capacity to accept new connections.")
_SlbDfpRealRowStatus_Type = RowStatus
_SlbDfpRealRowStatus_Object = MibTableColumn
slbDfpRealRowStatus = _SlbDfpRealRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 11, 1, 1, 6),
    _SlbDfpRealRowStatus_Type()
)
slbDfpRealRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbDfpRealRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    slbDfpRealRowStatus.setDescription("The row status is used by a management station to create or delete the row entry in slbDfpRealTable following the RowStatus textual convention.")
_SlbSasp_ObjectIdentity = ObjectIdentity
slbSasp = _SlbSasp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 12)
)
_SlbSaspTable_Object = MibTable
slbSaspTable = _SlbSaspTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 12, 1)
)
if mibBuilder.loadTexts:
    slbSaspTable.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspTable.setDescription("An entry containing information about the Server Application State Protocol (SASP). There is only one entry for each load balancer. This entry is created by the load balancer during initialization.")
_SlbSaspTableEntry_Object = MibTableRow
slbSaspTableEntry = _SlbSaspTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 12, 1, 1)
)
slbSaspTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
)
if mibBuilder.loadTexts:
    slbSaspTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspTableEntry.setDescription("Information for a particular local SLB entity using the SASP functionality. The SASP entry is identified by the slbEntity. The SASP entry includes all of the relevant information needed to run SASP on this particular slbEntity.")
_SlbSaspIdentifier_Type = SnmpAdminString
_SlbSaspIdentifier_Object = MibTableColumn
slbSaspIdentifier = _SlbSaspIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 12, 1, 1, 1),
    _SlbSaspIdentifier_Type()
)
slbSaspIdentifier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    slbSaspIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspIdentifier.setDescription("The unique identifier required by SASP for all load balancers. In a redundant system, where there is a master and backup load balancer, each load balancer must have different identifiers. The slbSaspIdentifier may only be changed when the slbSaspEnabled object is false. The default value of the slbSaspIdentfier is 'Cisco-<LB>', where <LB> is the Cisco acronoym for the load balancer.")
_SlbSaspEnabled_Type = TruthValue
_SlbSaspEnabled_Object = MibTableColumn
slbSaspEnabled = _SlbSaspEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 12, 1, 1, 2),
    _SlbSaspEnabled_Type()
)
slbSaspEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    slbSaspEnabled.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspEnabled.setDescription("Indicates whether the SASP functionality is currently in use by the load balancer. 'true' The SASP functionality is enabled on the load balancer. 'false' The SASP functionality is disabled on the load balancer.")
_SlbSaspHealth_Type = SlbSaspLBHealth
_SlbSaspHealth_Object = MibTableColumn
slbSaspHealth = _SlbSaspHealth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 12, 1, 1, 3),
    _SlbSaspHealth_Type()
)
slbSaspHealth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspHealth.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspHealth.setDescription("The health value reported to the SASP Agents via the Set Load Balancer State Message. The value represents the load balancer's ability to handle SASP messages.")
_SlbSaspRedundancy_Type = SlbSaspRedundancy
_SlbSaspRedundancy_Object = MibTableColumn
slbSaspRedundancy = _SlbSaspRedundancy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 12, 1, 1, 4),
    _SlbSaspRedundancy_Type()
)
slbSaspRedundancy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspRedundancy.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspRedundancy.setDescription("The Load Balancer's state in a redundant setup. The Load Balancer may still contact the SASP Agents, which are defined in the slbSaspAgentTable, regardless of the state. This is possible because every Load Balancer contacting a SASP Agent is required to have it's own unique identifier. Therefore, the master and backup Load Balancer MUST have different unique identifiers.")
_SlbSaspMaxAgents_Type = Unsigned32
_SlbSaspMaxAgents_Object = MibTableColumn
slbSaspMaxAgents = _SlbSaspMaxAgents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 12, 1, 1, 5),
    _SlbSaspMaxAgents_Type()
)
slbSaspMaxAgents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspMaxAgents.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMaxAgents.setDescription("The maximum number of SASP Agents that can be configured on the Load Balancer. The SASP Agents are configured via the slbSaspAgentTable.")
_SlbSaspMaxLbWeight_Type = Unsigned32
_SlbSaspMaxLbWeight_Object = MibTableColumn
slbSaspMaxLbWeight = _SlbSaspMaxLbWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 12, 1, 1, 6),
    _SlbSaspMaxLbWeight_Type()
)
slbSaspMaxLbWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspMaxLbWeight.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMaxLbWeight.setDescription("The maximum weight supported by the Load Balancer. Any weight reported for a SASP Member, which can be found within the slbSaspMemberSaspWeight object, MUST be converted to the Load Balancer's weight range. The minimum weight for a Load Balancer MUST be zero. A weight of zero indicates that the SASP Member is down and that the Member is not going to receive new connections.")
_SlbSaspAgents_ObjectIdentity = ObjectIdentity
slbSaspAgents = _SlbSaspAgents_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 13)
)
_SlbSaspAgentTable_Object = MibTable
slbSaspAgentTable = _SlbSaspAgentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 13, 1)
)
if mibBuilder.loadTexts:
    slbSaspAgentTable.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspAgentTable.setDescription("A table containing information about the SASP Agents. Rows can be created and destroyed. Columnar objects can be modified when the row is 'active'. Entries are added to this table via slbSaspAgentRowStatus. A SASP Agent is an application or device that is responsible for aggregating information regarding the performance of a SASP Member. The information is used to calculate a weight that is reported to the load balancer.")
_SlbSaspAgentTableEntry_Object = MibTableRow
slbSaspAgentTableEntry = _SlbSaspAgentTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 13, 1, 1)
)
slbSaspAgentTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbSaspAgentIpAddressType"),
    (0, "CISCO-SLB-MIB", "slbSaspAgentIpAddress"),
    (0, "CISCO-SLB-MIB", "slbSaspAgentPort"),
)
if mibBuilder.loadTexts:
    slbSaspAgentTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspAgentTableEntry.setDescription("The SASP Agent entry provides information for a particular SASP Agent on a local SLB entity. The objects provide the contact information and the current connection state of the Agent.")
_SlbSaspAgentIpAddressType_Type = InetAddressType
_SlbSaspAgentIpAddressType_Object = MibTableColumn
slbSaspAgentIpAddressType = _SlbSaspAgentIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 13, 1, 1, 1),
    _SlbSaspAgentIpAddressType_Type()
)
slbSaspAgentIpAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbSaspAgentIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspAgentIpAddressType.setDescription("Defines the IP address type used by the slbSaspAgentIpAddress.")
_SlbSaspAgentIpAddress_Type = InetAddress
_SlbSaspAgentIpAddress_Object = MibTableColumn
slbSaspAgentIpAddress = _SlbSaspAgentIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 13, 1, 1, 2),
    _SlbSaspAgentIpAddress_Type()
)
slbSaspAgentIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbSaspAgentIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspAgentIpAddress.setDescription("The IP address of the SASP Agent that is used for weight reporting.")
_SlbSaspAgentPort_Type = InetPortNumber
_SlbSaspAgentPort_Object = MibTableColumn
slbSaspAgentPort = _SlbSaspAgentPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 13, 1, 1, 3),
    _SlbSaspAgentPort_Type()
)
slbSaspAgentPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbSaspAgentPort.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspAgentPort.setDescription("The TCP Port number used when connecting to a SASP Agent.")
_SlbSaspAgentLabel_Type = SnmpAdminString
_SlbSaspAgentLabel_Object = MibTableColumn
slbSaspAgentLabel = _SlbSaspAgentLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 13, 1, 1, 4),
    _SlbSaspAgentLabel_Type()
)
slbSaspAgentLabel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbSaspAgentLabel.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspAgentLabel.setDescription("A label that can be assigned by the user for the SASP Agent during entry creation. The label should be in a human readable form that describes the SASP Agent. The description could be the physical location of the Agent or some other field relevant to the user. The label is provided for informational purposes only, and it does not affect the operation of the SASP Agent.")
_SlbSaspAgentState_Type = SlbSaspAgentState
_SlbSaspAgentState_Object = MibTableColumn
slbSaspAgentState = _SlbSaspAgentState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 13, 1, 1, 5),
    _SlbSaspAgentState_Type()
)
slbSaspAgentState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspAgentState.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspAgentState.setDescription("The current connection state of the SASP Agent. The load balancer does not give up trying to reach the SASP Agent when it is down.")
_SlbSaspAgentLastStateChange_Type = DateAndTime
_SlbSaspAgentLastStateChange_Object = MibTableColumn
slbSaspAgentLastStateChange = _SlbSaspAgentLastStateChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 13, 1, 1, 6),
    _SlbSaspAgentLastStateChange_Type()
)
slbSaspAgentLastStateChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspAgentLastStateChange.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspAgentLastStateChange.setDescription("Displays the date and time of the last state change that was incurred by the Agent. The time that is reported is only local time, so the timezone portion of the DateAndTime TC will not be specified.")
_SlbSaspAgentRowStatus_Type = RowStatus
_SlbSaspAgentRowStatus_Object = MibTableColumn
slbSaspAgentRowStatus = _SlbSaspAgentRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 13, 1, 1, 7),
    _SlbSaspAgentRowStatus_Type()
)
slbSaspAgentRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbSaspAgentRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspAgentRowStatus.setDescription("The row status is used by a management station to create or delete the row entry in slbSaspAgentTable following the RowStatus textual convention.")
_SlbSaspGroups_ObjectIdentity = ObjectIdentity
slbSaspGroups = _SlbSaspGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 14)
)
_SlbSaspGroupTable_Object = MibTable
slbSaspGroupTable = _SlbSaspGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 14, 1)
)
if mibBuilder.loadTexts:
    slbSaspGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspGroupTable.setDescription("A table containing information about the SASP Groups. Rows can be created and destroyed. Entries are added to this table via slbSaspGroupRowStatus. A SASP Group is a logical entity used within the SASP implementation to group SASP Members that are equivalent in function.")
_SlbSaspGroupTableEntry_Object = MibTableRow
slbSaspGroupTableEntry = _SlbSaspGroupTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 14, 1, 1)
)
slbSaspGroupTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbSaspGroupName"),
)
if mibBuilder.loadTexts:
    slbSaspGroupTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspGroupTableEntry.setDescription("The SASP Group table provides the information for a particular group associated with a SASP Agent on a local SLB entity.")
_SlbSaspGroupName_Type = SnmpAdminString
_SlbSaspGroupName_Object = MibTableColumn
slbSaspGroupName = _SlbSaspGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 14, 1, 1, 1),
    _SlbSaspGroupName_Type()
)
slbSaspGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbSaspGroupName.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspGroupName.setDescription("The SASP group represents the group of SASP Members that have the same functional capabilities.")
_SlbSaspGroupRowStatus_Type = RowStatus
_SlbSaspGroupRowStatus_Object = MibTableColumn
slbSaspGroupRowStatus = _SlbSaspGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 14, 1, 1, 2),
    _SlbSaspGroupRowStatus_Type()
)
slbSaspGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbSaspGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspGroupRowStatus.setDescription("The row status is used by a management station to create or delete the row entry in slbSaspGroupTable following the RowStatus textual convention. Removing the group from this table would have the effect of removing all of the SASP Members associated with this group from the SASP Member table.")
_SlbSaspMembers_ObjectIdentity = ObjectIdentity
slbSaspMembers = _SlbSaspMembers_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15)
)
_SlbSaspMemberTable_Object = MibTable
slbSaspMemberTable = _SlbSaspMemberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1)
)
if mibBuilder.loadTexts:
    slbSaspMemberTable.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberTable.setDescription("A table containing information about the SASP Members. Rows can be created and destroyed. Columnar objects can be modified when the row is 'active'. Entries are added to this table via slbSaspMemberRowStatus. A SASP Member is an entity configured on the load balancer to help distribute the load for one or more services.")
_SlbSaspMemberTableEntry_Object = MibTableRow
slbSaspMemberTableEntry = _SlbSaspMemberTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1, 1)
)
slbSaspMemberTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbSaspAgentIpAddressType"),
    (0, "CISCO-SLB-MIB", "slbSaspAgentIpAddress"),
    (0, "CISCO-SLB-MIB", "slbSaspAgentPort"),
    (0, "CISCO-SLB-MIB", "slbSaspGroupName"),
    (0, "CISCO-SLB-MIB", "slbSaspMemberIpAddressType"),
    (0, "CISCO-SLB-MIB", "slbSaspMemberIpAddress"),
    (0, "CISCO-SLB-MIB", "slbSaspMemberPort"),
    (0, "CISCO-SLB-MIB", "slbSaspMemberProtocol"),
)
if mibBuilder.loadTexts:
    slbSaspMemberTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberTableEntry.setDescription("The SASP Member table provides information about a particular SASP Member associated with a SASP Agent. Each entry contains all of the weight information that is necessary to use SASP on the load balancer. It is important that the SASP Member only report to one SASP Agent. This will avoid any weight reporting issues that may arise when the SASP Agent communicates with the load balancer.")
_SlbSaspMemberIpAddressType_Type = InetAddressType
_SlbSaspMemberIpAddressType_Object = MibTableColumn
slbSaspMemberIpAddressType = _SlbSaspMemberIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1, 1, 1),
    _SlbSaspMemberIpAddressType_Type()
)
slbSaspMemberIpAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbSaspMemberIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberIpAddressType.setDescription("Defines the IP address type of the slbSaspMemberIpAddress.")
_SlbSaspMemberIpAddress_Type = InetAddress
_SlbSaspMemberIpAddress_Object = MibTableColumn
slbSaspMemberIpAddress = _SlbSaspMemberIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1, 1, 2),
    _SlbSaspMemberIpAddress_Type()
)
slbSaspMemberIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbSaspMemberIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberIpAddress.setDescription("The IP address of the member. The IP address, along with the port and protocol type, is registered with the SASP Agent. The SASP Agent includes this information when reporting the weights for each member in either the 'Get Weights Reply' or the 'Send Weights Message'.")
_SlbSaspMemberPort_Type = InetPortNumber
_SlbSaspMemberPort_Object = MibTableColumn
slbSaspMemberPort = _SlbSaspMemberPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1, 1, 3),
    _SlbSaspMemberPort_Type()
)
slbSaspMemberPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbSaspMemberPort.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberPort.setDescription("The TCP or UDP port number associated with the slbSaspMemberIpAddress. The port number, along with the IP address and protocol type, is registered with the SASP Agent. The SASP Agent includes this information when reporting the weights for each member in either the 'Get Weights Reply' or the 'Send Weights Message'.")
_SlbSaspMemberProtocol_Type = CiscoIpProtocol
_SlbSaspMemberProtocol_Object = MibTableColumn
slbSaspMemberProtocol = _SlbSaspMemberProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1, 1, 4),
    _SlbSaspMemberProtocol_Type()
)
slbSaspMemberProtocol.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slbSaspMemberProtocol.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberProtocol.setDescription("The IP protocol type that is associated with the slbSaspMemberIpAddress and slbSaspMemberPort. The protocol type, along with the IP address and port number, is registered with the SASP Agent. The SASP Agent includes this information when reporting the weights for each member in either the 'Get Weights Reply' or the 'Send Weights Message'.")


class _SlbSaspMemberSaspWeight_Type(Unsigned32):
    """Custom type slbSaspMemberSaspWeight based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_SlbSaspMemberSaspWeight_Type.__name__ = "Unsigned32"
_SlbSaspMemberSaspWeight_Object = MibTableColumn
slbSaspMemberSaspWeight = _SlbSaspMemberSaspWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1, 1, 5),
    _SlbSaspMemberSaspWeight_Type()
)
slbSaspMemberSaspWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspMemberSaspWeight.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberSaspWeight.setDescription("The reported weight by the SASP Agent. The weights are reported via the 'Send Weights Message' or in the 'Get Weights Reply'. The reported weight MUST be converted to be within the Load Balancer's supported weight range, specified by the slbSaspMaxLbWeight object. The resulting weight value will be stored in the slbSaspMemberConvertedWeight object.")
_SlbSaspMemberConfidentWeight_Type = TruthValue
_SlbSaspMemberConfidentWeight_Object = MibTableColumn
slbSaspMemberConfidentWeight = _SlbSaspMemberConfidentWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1, 1, 6),
    _SlbSaspMemberConfidentWeight_Type()
)
slbSaspMemberConfidentWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspMemberConfidentWeight.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberConfidentWeight.setDescription("Represents the SASP Agent's confidence in the reported weight. 'true' Indicates the slbSaspMemberSaspWeight value is accurate and reflects the up-to-date real-time statistics collected by the SASP Agent. 'false' Indicates the SASP Agent is guessing the weight of the member based on prior knowledge. It is at the load balancer's discretion whether or not to use this weight. If not, the default weight must be used (slbSaspMemberDefaultWeight).")


class _SlbSaspMemberConvertedWeight_Type(Unsigned32):
    """Custom type slbSaspMemberConvertedWeight based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_SlbSaspMemberConvertedWeight_Type.__name__ = "Unsigned32"
_SlbSaspMemberConvertedWeight_Object = MibTableColumn
slbSaspMemberConvertedWeight = _SlbSaspMemberConvertedWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1, 1, 7),
    _SlbSaspMemberConvertedWeight_Type()
)
slbSaspMemberConvertedWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspMemberConvertedWeight.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberConvertedWeight.setDescription("The SASP weight converted to the local load balancer weight range. The load balancer's weight range is implementation dependent, as is the formula used to convert the weight. The following formula is an example weight conversion that could be used by the load balancer: answer => slbSaspMemberConvertedWeight maxLbWgt => slbSaspMaxLbWeight mbrSaspWgt => slbSaspMemberSaspWeight answer = ((mbrSaspWgt * maxLbWgt) / 65535) + 1 Note: There are two edge cases that need to be considered; when the mbrSaspWgt is 0 and 65535. If the mbrSaspWgt is 0, then the converted weight must also be 0 (the result of the calculation would be 1). If the mbrSaspWgt is 65535, then the converted weight must be the load balancers maximum weight (the result of the calculation would be the load balancers maxiumum weight plus 1).")


class _SlbSaspMemberDefaultWeight_Type(Unsigned32):
    """Custom type slbSaspMemberDefaultWeight based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_SlbSaspMemberDefaultWeight_Type.__name__ = "Unsigned32"
_SlbSaspMemberDefaultWeight_Object = MibTableColumn
slbSaspMemberDefaultWeight = _SlbSaspMemberDefaultWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1, 1, 8),
    _SlbSaspMemberDefaultWeight_Type()
)
slbSaspMemberDefaultWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbSaspMemberDefaultWeight.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberDefaultWeight.setDescription("The default weight assigned to the member if any SASP Agent weight reporting failure occurs. If there is a communication failure or if the slbSaspMemberConfidentWeight is false, then the load balancer should use this weight as its fallback weight when making load balancing decisions.")
_SlbSaspMemberWeightChanges_Type = Counter32
_SlbSaspMemberWeightChanges_Object = MibTableColumn
slbSaspMemberWeightChanges = _SlbSaspMemberWeightChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1, 1, 9),
    _SlbSaspMemberWeightChanges_Type()
)
slbSaspMemberWeightChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspMemberWeightChanges.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberWeightChanges.setDescription("The total number of times the weight has been modified by the SASP Agent.")
_SlbSaspMemberLastWeightChange_Type = DateAndTime
_SlbSaspMemberLastWeightChange_Object = MibTableColumn
slbSaspMemberLastWeightChange = _SlbSaspMemberLastWeightChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1, 1, 10),
    _SlbSaspMemberLastWeightChange_Type()
)
slbSaspMemberLastWeightChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspMemberLastWeightChange.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberLastWeightChange.setDescription("Displays the date and time of the last weight change. The time that is reported is only local time, so the timezone portion of the DateAndTime TC will not be specified. If there have been no reports, the empty string is returned.")
_SlbSaspMemberRowStatus_Type = RowStatus
_SlbSaspMemberRowStatus_Object = MibTableColumn
slbSaspMemberRowStatus = _SlbSaspMemberRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 15, 1, 1, 11),
    _SlbSaspMemberRowStatus_Type()
)
slbSaspMemberRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    slbSaspMemberRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspMemberRowStatus.setDescription("The row status is used by a management station to create or delete the row entry in slbSaspMemberTable following the RowStatus textual convention.")
_SlbSaspStats_ObjectIdentity = ObjectIdentity
slbSaspStats = _SlbSaspStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16)
)
_SlbSaspStatsTable_Object = MibTable
slbSaspStatsTable = _SlbSaspStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1)
)
if mibBuilder.loadTexts:
    slbSaspStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsTable.setDescription("A table containing information about the Server Application State Protocol Statistics. Rows are created and destroyed when an entry for the slbSaspAgentTable is created or destroy via the slbSaspAgentRowStatus.")
_SlbSaspStatsTableEntry_Object = MibTableRow
slbSaspStatsTableEntry = _SlbSaspStatsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1, 1)
)
slbSaspStatsTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbSaspAgentIpAddressType"),
    (0, "CISCO-SLB-MIB", "slbSaspAgentIpAddress"),
    (0, "CISCO-SLB-MIB", "slbSaspAgentPort"),
)
if mibBuilder.loadTexts:
    slbSaspStatsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsTableEntry.setDescription("Each entry corresponds to a SASP Agent from the slbSaspAgentTable. Each entry contains statistics related to the transmitted and received SASP messages. A slbSaspStatsTableEntry cannot exist without a corresponding entry in the slbSaspAgentTable.")
_SlbSaspStatsTxRegMsgs_Type = Counter32
_SlbSaspStatsTxRegMsgs_Object = MibTableColumn
slbSaspStatsTxRegMsgs = _SlbSaspStatsTxRegMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1, 1, 1),
    _SlbSaspStatsTxRegMsgs_Type()
)
slbSaspStatsTxRegMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspStatsTxRegMsgs.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsTxRegMsgs.setDescription("The total number of SASP Registration Requests transmitted from the load balancer to the SASP Agent. The registration message informs the Agent to start reporting the server weight for each member listed in the message.")
_SlbSaspStatsTxDeregMsgs_Type = Counter32
_SlbSaspStatsTxDeregMsgs_Object = MibTableColumn
slbSaspStatsTxDeregMsgs = _SlbSaspStatsTxDeregMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1, 1, 2),
    _SlbSaspStatsTxDeregMsgs_Type()
)
slbSaspStatsTxDeregMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspStatsTxDeregMsgs.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsTxDeregMsgs.setDescription("The total number of SASP Deregistration Requests transmitted from the load balancer to the SASP Agent. The deregistration message informs the Agent to stop reporting the server weight for each member listed in the message.")
_SlbSaspStatsTxGetWeightMsgs_Type = Counter32
_SlbSaspStatsTxGetWeightMsgs_Object = MibTableColumn
slbSaspStatsTxGetWeightMsgs = _SlbSaspStatsTxGetWeightMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1, 1, 3),
    _SlbSaspStatsTxGetWeightMsgs_Type()
)
slbSaspStatsTxGetWeightMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspStatsTxGetWeightMsgs.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsTxGetWeightMsgs.setDescription("The total number of SASP Get Weight Requests transmitted from the load balancer to the SASP Agent. The get weights message is only used when the load balancer is actively retrieving the weight for each member.")
_SlbSaspStatsTxSetLBStateMsgs_Type = Counter32
_SlbSaspStatsTxSetLBStateMsgs_Object = MibTableColumn
slbSaspStatsTxSetLBStateMsgs = _SlbSaspStatsTxSetLBStateMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1, 1, 4),
    _SlbSaspStatsTxSetLBStateMsgs_Type()
)
slbSaspStatsTxSetLBStateMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspStatsTxSetLBStateMsgs.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsTxSetLBStateMsgs.setDescription("The total number of SASP Set Load Balancer State Requests transmitted from the load balancer to the SASP Agent. The message is used to inform the SASP Agent of the load balancer's health and its current options.")
_SlbSaspStatsTxSetMemStateMsgs_Type = Counter32
_SlbSaspStatsTxSetMemStateMsgs_Object = MibTableColumn
slbSaspStatsTxSetMemStateMsgs = _SlbSaspStatsTxSetMemStateMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1, 1, 5),
    _SlbSaspStatsTxSetMemStateMsgs_Type()
)
slbSaspStatsTxSetMemStateMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspStatsTxSetMemStateMsgs.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsTxSetMemStateMsgs.setDescription("The total number of SASP Set Member State Requests transmitted from the load balancer to the SASP Agent. This message is used to inform the SASP Agent that a member has either been activated, or has dropped out of service.")
_SlbSaspStatsRxSendWeightMsgs_Type = Counter32
_SlbSaspStatsRxSendWeightMsgs_Object = MibTableColumn
slbSaspStatsRxSendWeightMsgs = _SlbSaspStatsRxSendWeightMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1, 1, 6),
    _SlbSaspStatsRxSendWeightMsgs_Type()
)
slbSaspStatsRxSendWeightMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspStatsRxSendWeightMsgs.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsRxSendWeightMsgs.setDescription("The total number of SASP Send Weight Messages received from the SASP Agent. This message is used to update the member weights when the load balancer is passively retrieving them.")
_SlbSaspStatsRxRegMsgs_Type = Counter32
_SlbSaspStatsRxRegMsgs_Object = MibTableColumn
slbSaspStatsRxRegMsgs = _SlbSaspStatsRxRegMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1, 1, 7),
    _SlbSaspStatsRxRegMsgs_Type()
)
slbSaspStatsRxRegMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspStatsRxRegMsgs.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsRxRegMsgs.setDescription("The total number of SASP Registration Replies received from the SASP Agent. This response indicates whether the transmitted registration request was successful, or had a failure.")
_SlbSaspStatsRxDeregMsgs_Type = Counter32
_SlbSaspStatsRxDeregMsgs_Object = MibTableColumn
slbSaspStatsRxDeregMsgs = _SlbSaspStatsRxDeregMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1, 1, 8),
    _SlbSaspStatsRxDeregMsgs_Type()
)
slbSaspStatsRxDeregMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspStatsRxDeregMsgs.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsRxDeregMsgs.setDescription("The total number of SASP Deregistration Replies received from the SASP Agent. This response indicates whether the transmitted request was successful, or had a failure.")
_SlbSaspStatsRxGetWeightMsgs_Type = Counter32
_SlbSaspStatsRxGetWeightMsgs_Object = MibTableColumn
slbSaspStatsRxGetWeightMsgs = _SlbSaspStatsRxGetWeightMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1, 1, 9),
    _SlbSaspStatsRxGetWeightMsgs_Type()
)
slbSaspStatsRxGetWeightMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspStatsRxGetWeightMsgs.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsRxGetWeightMsgs.setDescription("The total number of SASP Get Weight Replies received from the SASP Agent. This response contains the current weights for the requested members. This message is used when the load balancer is actively retrieving member weights.")
_SlbSaspStatsRxSetLBStateMsgs_Type = Counter32
_SlbSaspStatsRxSetLBStateMsgs_Object = MibTableColumn
slbSaspStatsRxSetLBStateMsgs = _SlbSaspStatsRxSetLBStateMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1, 1, 10),
    _SlbSaspStatsRxSetLBStateMsgs_Type()
)
slbSaspStatsRxSetLBStateMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspStatsRxSetLBStateMsgs.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsRxSetLBStateMsgs.setDescription("The total number of SASP Set Load Balancer State Replies received from the SASP Agent. The response indicates whether the transmitted request was successful, or had a failure.")
_SlbSaspStatsRxSetMemStateMsgs_Type = Counter32
_SlbSaspStatsRxSetMemStateMsgs_Object = MibTableColumn
slbSaspStatsRxSetMemStateMsgs = _SlbSaspStatsRxSetMemStateMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 1, 16, 1, 1, 11),
    _SlbSaspStatsRxSetMemStateMsgs_Type()
)
slbSaspStatsRxSetMemStateMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slbSaspStatsRxSetMemStateMsgs.setStatus("current")
if mibBuilder.loadTexts:
    slbSaspStatsRxSetMemStateMsgs.setDescription("The total number of SASP Set Member State Replies received from the SASP Agent. The response indicates whether the transmitted request was successful, or had a failure.")
_CiscoSlbMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoSlbMIBNotificationPrefix = _CiscoSlbMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 2)
)
_CiscoSlbMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoSlbMIBNotifications = _CiscoSlbMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 2, 0)
)
_CiscoSlbMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSlbMIBConformance = _CiscoSlbMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3)
)
_CiscoSlbMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSlbMIBCompliances = _CiscoSlbMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 1)
)
_CiscoSlbMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSlbMIBGroups = _CiscoSlbMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2)
)

# Managed Objects groups

ciscoSlbStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 1)
)
ciscoSlbStatsGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbStatsUnassistedSwitchingPkts"),
        ("CISCO-SLB-MIB", "slbStatsUnassistedSwitchingHCPks"),
        ("CISCO-SLB-MIB", "slbStatsAssistedSwitchingPkts"),
        ("CISCO-SLB-MIB", "slbStatsAssistedSwitchingHCPkts"),
        ("CISCO-SLB-MIB", "slbStatsCreatedConnections"),
        ("CISCO-SLB-MIB", "slbStatsCreatedHCConnections"),
        ("CISCO-SLB-MIB", "slbStatsEstablishedConnections"),
        ("CISCO-SLB-MIB", "slbStatsEstablishedHCConnections"),
        ("CISCO-SLB-MIB", "slbStatsDestroyedConnections"),
        ("CISCO-SLB-MIB", "slbStatsDestroyedHCConnections"),
        ("CISCO-SLB-MIB", "slbStatsReassignedConnections"),
        ("CISCO-SLB-MIB", "slbStatsReassignedHCConnections"),
        ("CISCO-SLB-MIB", "slbStatsZombies"),
        ("CISCO-SLB-MIB", "slbStatsHCZombies"))
)
if mibBuilder.loadTexts:
    ciscoSlbStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbStatsGroup.setDescription("SLB Statistic objects.")

ciscoSlbServerFarmsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 2)
)
ciscoSlbServerFarmsGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbServerFarmPredictor"),
        ("CISCO-SLB-MIB", "slbServerFarmNat"),
        ("CISCO-SLB-MIB", "slbServerFarmNumberOfRealServers"),
        ("CISCO-SLB-MIB", "slbServerFarmBindId"),
        ("CISCO-SLB-MIB", "slbServerFarmRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSlbServerFarmsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbServerFarmsGroup.setDescription("The SLB serverfarm objects.")

ciscoSlbRealServersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 3)
)
ciscoSlbRealServersGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbRealState"),
        ("CISCO-SLB-MIB", "slbRealNumberOfConnections"),
        ("CISCO-SLB-MIB", "slbRealNumberOfDummyConnections"),
        ("CISCO-SLB-MIB", "slbRealMaxConnections"),
        ("CISCO-SLB-MIB", "slbRealAdminWeight"),
        ("CISCO-SLB-MIB", "slbRealOperWeight"),
        ("CISCO-SLB-MIB", "slbRealMetric"),
        ("CISCO-SLB-MIB", "slbRealReassign"),
        ("CISCO-SLB-MIB", "slbRealRetryInterval"),
        ("CISCO-SLB-MIB", "slbRealFailedConnections"),
        ("CISCO-SLB-MIB", "slbRealFailedClients"),
        ("CISCO-SLB-MIB", "slbRealConsecutiveFails"),
        ("CISCO-SLB-MIB", "slbRealTotalFails"),
        ("CISCO-SLB-MIB", "slbRealRowStatus"),
        ("CISCO-SLB-MIB", "slbRealTotalConnections"),
        ("CISCO-SLB-MIB", "slbRealHCTotalConnections"))
)
if mibBuilder.loadTexts:
    ciscoSlbRealServersGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbRealServersGroup.setDescription("The SLB real server objects.")

ciscoSlbVirtualServersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 4)
)
ciscoSlbVirtualServersGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbVirtualServerState"),
        ("CISCO-SLB-MIB", "slbVirtualIndex"),
        ("CISCO-SLB-MIB", "slbVirtualIpAddress"),
        ("CISCO-SLB-MIB", "slbVirtualPort"),
        ("CISCO-SLB-MIB", "slbVirtualProtocol"),
        ("CISCO-SLB-MIB", "slbVirtualService"),
        ("CISCO-SLB-MIB", "slbVirtualAdvertise"),
        ("CISCO-SLB-MIB", "slbVirtualFarmName"),
        ("CISCO-SLB-MIB", "slbVirtualDelayTimer"),
        ("CISCO-SLB-MIB", "slbVirtualIdleTimer"),
        ("CISCO-SLB-MIB", "slbVirtualStickyTimer"),
        ("CISCO-SLB-MIB", "slbVirtualStickyGroup"),
        ("CISCO-SLB-MIB", "slbVirtualSynguardCount"),
        ("CISCO-SLB-MIB", "slbVirtualSynguardPeriod"),
        ("CISCO-SLB-MIB", "slbVirtualRowStatus"),
        ("CISCO-SLB-MIB", "slbVirtualNumberOfConnections"),
        ("CISCO-SLB-MIB", "slbVirtualTotalConnections"),
        ("CISCO-SLB-MIB", "slbVirtualHCTotalConnections"))
)
if mibBuilder.loadTexts:
    ciscoSlbVirtualServersGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbVirtualServersGroup.setDescription("The SLB virtual server objects.")

ciscoSlbConnectionsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 5)
)
ciscoSlbConnectionsGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbConnectionState"),
        ("CISCO-SLB-MIB", "slbConnectionRealIpAddr"),
        ("CISCO-SLB-MIB", "slbConnectionServerPort"),
        ("CISCO-SLB-MIB", "slbConnectionNumCacheEntries"),
        ("CISCO-SLB-MIB", "slbConnectionSynCount"))
)
if mibBuilder.loadTexts:
    ciscoSlbConnectionsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbConnectionsGroup.setDescription("The SLB connection objects.")

ciscoSlbVirtualClientsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 6)
)
ciscoSlbVirtualClientsGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbVirtualClientExclude"),
        ("CISCO-SLB-MIB", "slbVirtualClientRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSlbVirtualClientsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbVirtualClientsGroup.setDescription("The SLB virtual client objects.")

ciscoSlbStickyObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 7)
)
ciscoSlbStickyObjectsGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbStickyObjectRealIpAddress"),
        ("CISCO-SLB-MIB", "slbStickyObjectConnectionCount"),
        ("CISCO-SLB-MIB", "slbStickyObjectFtpControlCount"),
        ("CISCO-SLB-MIB", "slbStickyObjectRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSlbStickyObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbStickyObjectsGroup.setDescription("The SLB sticky objects.")

ciscoSlbDfpPasswordGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 8)
)
ciscoSlbDfpPasswordGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbDfpPasswordPending"),
        ("CISCO-SLB-MIB", "slbDfpPasswordTimeout"),
        ("CISCO-SLB-MIB", "slbDfpPasswordRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSlbDfpPasswordGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbDfpPasswordGroup.setDescription("SLB DFP password objects.")

ciscoSlbDfpAgentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 9)
)
ciscoSlbDfpAgentGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbDfpAgentState"),
        ("CISCO-SLB-MIB", "slbDfpAgentTimeout"),
        ("CISCO-SLB-MIB", "slbDfpAgentRetryCount"),
        ("CISCO-SLB-MIB", "slbDfpAgentInterval"),
        ("CISCO-SLB-MIB", "slbDfpAgentRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSlbDfpAgentGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbDfpAgentGroup.setDescription("The SLB DFP agent objects.")

ciscoSlbDfpRealGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 10)
)
ciscoSlbDfpRealGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbDfpRealWeight"),
        ("CISCO-SLB-MIB", "slbDfpRealRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSlbDfpRealGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbDfpRealGroup.setDescription("The SLB DFP real server objects.")

ciscoSlbNotifEnabledGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 11)
)
ciscoSlbNotifEnabledGroup.setObjects(
      *(("CISCO-SLB-MIB", "cSlbVirtStateChangeNotifEnabled"),
        ("CISCO-SLB-MIB", "cSlbRealStateChangeNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoSlbNotifEnabledGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSlbNotifEnabledGroup.setDescription("The SLB Notification Truth Value objects.")

ciscoSlbVirtualServersAddGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 12)
)
ciscoSlbVirtualServersAddGroup.setObjects(
    ("CISCO-SLB-MIB", "slbVirtualMask")
)
if mibBuilder.loadTexts:
    ciscoSlbVirtualServersAddGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbVirtualServersAddGroup.setDescription("A collection of additional SlbVirtualServer objects used to further define an Slb virtual server.")

ciscoSlbSaspGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 14)
)
ciscoSlbSaspGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbSaspIdentifier"),
        ("CISCO-SLB-MIB", "slbSaspEnabled"),
        ("CISCO-SLB-MIB", "slbSaspHealth"),
        ("CISCO-SLB-MIB", "slbSaspRedundancy"),
        ("CISCO-SLB-MIB", "slbSaspMaxAgents"),
        ("CISCO-SLB-MIB", "slbSaspMaxLbWeight"))
)
if mibBuilder.loadTexts:
    ciscoSlbSaspGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbSaspGroup.setDescription("The SLB SASP objects.")

ciscoSlbSaspAgentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 15)
)
ciscoSlbSaspAgentGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbSaspAgentLabel"),
        ("CISCO-SLB-MIB", "slbSaspAgentState"),
        ("CISCO-SLB-MIB", "slbSaspAgentLastStateChange"),
        ("CISCO-SLB-MIB", "slbSaspAgentRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSlbSaspAgentGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbSaspAgentGroup.setDescription("The SLB SASP Agent objects.")

ciscoSlbSaspGroupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 16)
)
ciscoSlbSaspGroupGroup.setObjects(
    ("CISCO-SLB-MIB", "slbSaspGroupRowStatus")
)
if mibBuilder.loadTexts:
    ciscoSlbSaspGroupGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbSaspGroupGroup.setDescription("The SLB SASP Group objects.")

ciscoSlbSaspMemberGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 17)
)
ciscoSlbSaspMemberGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbSaspMemberSaspWeight"),
        ("CISCO-SLB-MIB", "slbSaspMemberConfidentWeight"),
        ("CISCO-SLB-MIB", "slbSaspMemberConvertedWeight"),
        ("CISCO-SLB-MIB", "slbSaspMemberDefaultWeight"),
        ("CISCO-SLB-MIB", "slbSaspMemberWeightChanges"),
        ("CISCO-SLB-MIB", "slbSaspMemberLastWeightChange"),
        ("CISCO-SLB-MIB", "slbSaspMemberRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSlbSaspMemberGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbSaspMemberGroup.setDescription("The SLB SASP Member objects.")

ciscoSlbSaspStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 18)
)
ciscoSlbSaspStatsGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbSaspStatsTxRegMsgs"),
        ("CISCO-SLB-MIB", "slbSaspStatsTxDeregMsgs"),
        ("CISCO-SLB-MIB", "slbSaspStatsTxGetWeightMsgs"),
        ("CISCO-SLB-MIB", "slbSaspStatsTxSetLBStateMsgs"),
        ("CISCO-SLB-MIB", "slbSaspStatsTxSetMemStateMsgs"),
        ("CISCO-SLB-MIB", "slbSaspStatsRxSendWeightMsgs"),
        ("CISCO-SLB-MIB", "slbSaspStatsRxRegMsgs"),
        ("CISCO-SLB-MIB", "slbSaspStatsRxDeregMsgs"),
        ("CISCO-SLB-MIB", "slbSaspStatsRxGetWeightMsgs"),
        ("CISCO-SLB-MIB", "slbSaspStatsRxSetLBStateMsgs"),
        ("CISCO-SLB-MIB", "slbSaspStatsRxSetMemStateMsgs"))
)
if mibBuilder.loadTexts:
    ciscoSlbSaspStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbSaspStatsGroup.setDescription("A collection of objects providing SLB SASP statistics.")

ciscoSlbVServerInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 21)
)
ciscoSlbVServerInfoGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbVServerClassMap"),
        ("CISCO-SLB-MIB", "slbVServerPolicyMap"),
        ("CISCO-SLB-MIB", "slbVServerState"),
        ("CISCO-SLB-MIB", "slbVServerStateChangeDescr"),
        ("CISCO-SLB-MIB", "slbVServerNumberOfConnections"),
        ("CISCO-SLB-MIB", "slbVServerTotalConnections"))
)
if mibBuilder.loadTexts:
    ciscoSlbVServerInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSlbVServerInfoGroup.setDescription("The list of objects that are applicable to virtual server statistics.")

ciscoSlbVServerIPGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 22)
)
ciscoSlbVServerIPGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbVServerIpAddressType"),
        ("CISCO-SLB-MIB", "slbVServerIpAddress"),
        ("CISCO-SLB-MIB", "slbVServerIpMask"),
        ("CISCO-SLB-MIB", "slbVServerProtocol"),
        ("CISCO-SLB-MIB", "slbVServerPortLow"),
        ("CISCO-SLB-MIB", "slbVServerPortHigh"),
        ("CISCO-SLB-MIB", "slbVServerStorageType"),
        ("CISCO-SLB-MIB", "slbVServerRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSlbVServerIPGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbVServerIPGroup.setDescription("The list of objects that are applicable to virtual server identified by IP Address/Port.")

ciscoSlbVServerNotifEnabledGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 23)
)
ciscoSlbVServerNotifEnabledGroup.setObjects(
    ("CISCO-SLB-MIB", "cSlbVServerStateChangeNotifEnabled")
)
if mibBuilder.loadTexts:
    ciscoSlbVServerNotifEnabledGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbVServerNotifEnabledGroup.setDescription("The object used for enabling/disabling Virtual Server notifications.")

ciscoSlbNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 25)
)
ciscoSlbNotifObjectsGroup.setObjects(
      *(("CISCO-SLB-MIB", "slbInetAddressType"),
        ("CISCO-SLB-MIB", "slbInetAddress"),
        ("CISCO-SLB-MIB", "slbName"),
        ("CISCO-SLB-MIB", "slbPort"))
)
if mibBuilder.loadTexts:
    ciscoSlbNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbNotifObjectsGroup.setDescription("A collection of generic objects that are applicable to slb module.")

ciscoSlbNotifEnabledGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 26)
)
ciscoSlbNotifEnabledGroupRev2.setObjects(
      *(("CISCO-SLB-MIB", "cSlbVirtualServerStateChangeNotifEnabled"),
        ("CISCO-SLB-MIB", "cSlbRealServerStateChangeNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoSlbNotifEnabledGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbNotifEnabledGroupRev2.setDescription("The SLB Notification Truth Value objects.")

ciscoSlbVServerInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 28)
)
ciscoSlbVServerInfoGroupRev1.setObjects(
      *(("CISCO-SLB-MIB", "slbVServerClassMap"),
        ("CISCO-SLB-MIB", "slbVServerPolicyMap"),
        ("CISCO-SLB-MIB", "slbVServerState"),
        ("CISCO-SLB-MIB", "slbVServerStateChangeDescr"),
        ("CISCO-SLB-MIB", "slbVServerNumberOfConnections"),
        ("CISCO-SLB-MIB", "slbVServerTotalConnections"),
        ("CISCO-SLB-MIB", "slbVServerDroppedConnections"),
        ("CISCO-SLB-MIB", "slbVServerClientPacketCounts"),
        ("CISCO-SLB-MIB", "slbVServerPacketCounts"),
        ("CISCO-SLB-MIB", "slbVServerClientByteCounts"),
        ("CISCO-SLB-MIB", "slbVServerByteCounts"),
        ("CISCO-SLB-MIB", "slbVServerMaxConnLimitDropCounts"),
        ("CISCO-SLB-MIB", "slbVServerConnRateLimitDropCounts"),
        ("CISCO-SLB-MIB", "slbVServerBWRateLimitDropCounts"))
)
if mibBuilder.loadTexts:
    ciscoSlbVServerInfoGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSlbVServerInfoGroupRev1.setDescription("The list of objects that are applicable to virtual server statistics.")

ciscoSlbVServerInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 29)
)
ciscoSlbVServerInfoGroupRev2.setObjects(
      *(("CISCO-SLB-MIB", "slbVServerClassMap"),
        ("CISCO-SLB-MIB", "slbVServerPolicyMap"),
        ("CISCO-SLB-MIB", "slbVServerState"),
        ("CISCO-SLB-MIB", "slbVServerStateChangeDescr"),
        ("CISCO-SLB-MIB", "slbVServerNumberOfConnections"),
        ("CISCO-SLB-MIB", "slbVServerTotalConnections"),
        ("CISCO-SLB-MIB", "slbVServerDroppedConnections"),
        ("CISCO-SLB-MIB", "slbVServerClientPacketCounts"),
        ("CISCO-SLB-MIB", "slbVServerPacketCounts"),
        ("CISCO-SLB-MIB", "slbVServerClientByteCounts"),
        ("CISCO-SLB-MIB", "slbVServerByteCounts"),
        ("CISCO-SLB-MIB", "slbVServerMaxConnLimitDropCounts"),
        ("CISCO-SLB-MIB", "slbVServerConnRateLimitDropCounts"),
        ("CISCO-SLB-MIB", "slbVServerBandWidthRateLimitDropCounts"),
        ("CISCO-SLB-MIB", "slbVServerL4Decisions"),
        ("CISCO-SLB-MIB", "slbVServerL7Decisions"),
        ("CISCO-SLB-MIB", "slbVServerEstablishedConnections"))
)
if mibBuilder.loadTexts:
    ciscoSlbVServerInfoGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbVServerInfoGroupRev2.setDescription("The list of objects that are applicable to virtual server statistics.")


# Notification objects

ciscoSlbVirtualStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 2, 0, 1)
)
ciscoSlbVirtualStateChange.setObjects(
    ("CISCO-SLB-MIB", "slbVirtualServerState")
)
if mibBuilder.loadTexts:
    ciscoSlbVirtualStateChange.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSlbVirtualStateChange.setDescription("The notification generated when a virtual server changes to a new state. The value of slbVirtualServerState indicates the new state.")

ciscoSlbRealStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 2, 0, 2)
)
ciscoSlbRealStateChange.setObjects(
    ("CISCO-SLB-MIB", "slbRealState")
)
if mibBuilder.loadTexts:
    ciscoSlbRealStateChange.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSlbRealStateChange.setDescription("The notification generated when a real server changes to a new state. The value of slbRealServerState indicates the new state.")

ciscoSlbSaspStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 2, 0, 3)
)
ciscoSlbSaspStateChange.setObjects(
    ("CISCO-SLB-MIB", "slbSaspEnabled")
)
if mibBuilder.loadTexts:
    ciscoSlbSaspStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbSaspStateChange.setDescription("The notification generated when the SASP functionality has been enabled or disabled on the Load Balancer.")

ciscoSlbSaspAgentStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 2, 0, 4)
)
ciscoSlbSaspAgentStateChange.setObjects(
    ("CISCO-SLB-MIB", "slbSaspAgentState")
)
if mibBuilder.loadTexts:
    ciscoSlbSaspAgentStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbSaspAgentStateChange.setDescription("The notification generated when a SASP Agent changes to a new state.")

ciscoSlbVServerStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 2, 0, 5)
)
ciscoSlbVServerStateChange.setObjects(
      *(("CISCO-SLB-MIB", "slbVServerState"),
        ("CISCO-SLB-MIB", "slbVServerStateChangeDescr"),
        ("CISCO-SLB-MIB", "slbVServerClassMap"),
        ("CISCO-SLB-MIB", "slbVServerPolicyMap"))
)
if mibBuilder.loadTexts:
    ciscoSlbVServerStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbVServerStateChange.setDescription("The notification generated when a virtual server state is changed.")

ciscoSlbVServerVIPStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 2, 0, 6)
)
ciscoSlbVServerVIPStateChange.setObjects(
      *(("CISCO-SLB-MIB", "slbVServerState"),
        ("CISCO-SLB-MIB", "slbVServerStateChangeDescr"),
        ("CISCO-SLB-MIB", "slbVServerClassMap"),
        ("CISCO-SLB-MIB", "slbVServerPolicyMap"),
        ("CISCO-SLB-MIB", "slbVServerIpAddressType"),
        ("CISCO-SLB-MIB", "slbVServerIpAddress"),
        ("CISCO-SLB-MIB", "slbVServerProtocol"))
)
if mibBuilder.loadTexts:
    ciscoSlbVServerVIPStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbVServerVIPStateChange.setDescription("The notification generated when configuration or association of virtual server IP address(VIP) changes.")

ciscoSlbVirtualServerStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 2, 0, 7)
)
ciscoSlbVirtualServerStateChange.setObjects(
      *(("ENTITY-MIB", "entPhysicalParentRelPos"),
        ("CISCO-SLB-MIB", "slbVirtualServerState"),
        ("CISCO-SLB-MIB", "slbVirtualIpAddress"),
        ("CISCO-SLB-MIB", "slbVirtualProtocol"),
        ("CISCO-SLB-MIB", "slbVirtualPort"),
        ("CISCO-SLB-MIB", "slbName"))
)
if mibBuilder.loadTexts:
    ciscoSlbVirtualServerStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbVirtualServerStateChange.setDescription("This notification is generated when a virtual server changes to a new state. - entPhysicalParentRelPos contains the slot number of the module. - slbVirtualServerState contains the new state of the virtual server identified by slbVirtualServerName. - slbVirtualIpAddress contains the ip address of the virtual server identified by slbVirtualServerName. - slbVirtualProtocol contains the protocol of the virtual server identified by slbVirtualServerName. - slbVirtualPort contains the port number of the virtual server identified by slbVirtualServerName. - slbName contains the name of the virtual server identified by slbVirtualServerName.")

ciscoSlbRealServerStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 2, 0, 8)
)
ciscoSlbRealServerStateChange.setObjects(
      *(("ENTITY-MIB", "entPhysicalParentRelPos"),
        ("CISCO-SLB-MIB", "slbRealState"),
        ("CISCO-SLB-MIB", "slbInetAddressType"),
        ("CISCO-SLB-MIB", "slbInetAddress"),
        ("CISCO-SLB-MIB", "slbPort"),
        ("CISCO-SLB-MIB", "slbName"))
)
if mibBuilder.loadTexts:
    ciscoSlbRealServerStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbRealServerStateChange.setDescription("This notification is generated when a real server changes to a new state. - entPhysicalParentRelPos contains the slot number of the module. - slbRealState contains the new state of real server identified by slbRealIpAddress. - slbInetAddressType contains the type of IP address configured in slbInetAddress. - slbInetAddress contains the ip address of the real server identified by the INDEX object slbRealIpAddress. - slbPort contains the TCP/UDP port of the real server identified by the INDEX object slbRealPort. - slbName contains the serverfarm name atached to to the real server identified by the INDEX object slbRealServerFarmName.")


# Notifications groups

ciscoSlbNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 13)
)
ciscoSlbNotifGroup.setObjects(
      *(("CISCO-SLB-MIB", "ciscoSlbVirtualStateChange"),
        ("CISCO-SLB-MIB", "ciscoSlbRealStateChange"))
)
if mibBuilder.loadTexts:
    ciscoSlbNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSlbNotifGroup.setDescription("A collection of objects providing SLB notifications.")

ciscoSlbSaspNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 19)
)
ciscoSlbSaspNotifGroup.setObjects(
      *(("CISCO-SLB-MIB", "ciscoSlbSaspStateChange"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspAgentStateChange"))
)
if mibBuilder.loadTexts:
    ciscoSlbSaspNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbSaspNotifGroup.setDescription("A collection of objects providing SASP notifications.")

ciscoSlbVServerNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 24)
)
ciscoSlbVServerNotifGroup.setObjects(
      *(("CISCO-SLB-MIB", "ciscoSlbVServerStateChange"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerVIPStateChange"))
)
if mibBuilder.loadTexts:
    ciscoSlbVServerNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbVServerNotifGroup.setDescription("A collection of objects providing Virtual Server notifications.")

ciscoSlbNotifGroupRev2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 2, 27)
)
ciscoSlbNotifGroupRev2.setObjects(
      *(("CISCO-SLB-MIB", "ciscoSlbVirtualServerStateChange"),
        ("CISCO-SLB-MIB", "ciscoSlbRealServerStateChange"))
)
if mibBuilder.loadTexts:
    ciscoSlbNotifGroupRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbNotifGroupRev2.setDescription("A collection of objects providing SLB notifications.")


# Agent capabilities


# Module compliance

ciscoSlbMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 1, 1)
)
ciscoSlbMIBCompliance.setObjects(
      *(("CISCO-SLB-MIB", "ciscoSlbStatsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpPasswordGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbServerFarmsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbRealServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbConnectionsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualClientsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbStickyObjectsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpAgentGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpRealGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifEnabledGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlbMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSlbMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco SLB MIB")

ciscoSlbMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 1, 2)
)
ciscoSlbMIBComplianceRev1.setObjects(
      *(("CISCO-SLB-MIB", "ciscoSlbStatsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpPasswordGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbServerFarmsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbRealServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbConnectionsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualClientsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbStickyObjectsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpAgentGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpRealGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifEnabledGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlbMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSlbMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco SLB MIB")

ciscoSlbMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 1, 3)
)
ciscoSlbMIBComplianceRev2.setObjects(
      *(("CISCO-SLB-MIB", "ciscoSlbStatsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpPasswordGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbServerFarmsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbRealServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbConnectionsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualClientsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbStickyObjectsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpAgentGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpRealGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifEnabledGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspAgentGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspGroupGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspMemberGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspStatsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlbMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSlbMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco SLB MIB")

ciscoSlbMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 1, 4)
)
ciscoSlbMIBComplianceRev3.setObjects(
      *(("CISCO-SLB-MIB", "ciscoSlbStatsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpPasswordGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbServerFarmsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbRealServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbConnectionsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbStickyObjectsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpAgentGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpRealGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifEnabledGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspAgentGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspGroupGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspMemberGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspStatsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspNotifGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualClientsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerInfoGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerIPGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerNotifEnabledGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlbMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSlbMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco SLB MIB")

ciscoSlbMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 1, 5)
)
ciscoSlbMIBComplianceRev4.setObjects(
      *(("CISCO-SLB-MIB", "ciscoSlbStatsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpPasswordGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbServerFarmsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbRealServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbConnectionsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbStickyObjectsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpAgentGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpRealGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifEnabledGroupRev2"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifGroupRev2"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspAgentGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspGroupGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspMemberGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspStatsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspNotifGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualClientsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerInfoGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerIPGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerNotifEnabledGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerNotifGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifObjectsGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlbMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSlbMIBComplianceRev4.setDescription("The compliance statement for entities which implement the Cisco SLB MIB")

ciscoSlbMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 1, 6)
)
ciscoSlbMIBComplianceRev5.setObjects(
      *(("CISCO-SLB-MIB", "ciscoSlbStatsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpPasswordGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbServerFarmsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbRealServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbConnectionsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbStickyObjectsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpAgentGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpRealGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifEnabledGroupRev2"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifGroupRev2"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspAgentGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspGroupGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspMemberGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspStatsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspNotifGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualClientsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerInfoGroupRev1"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerIPGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerNotifEnabledGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerNotifGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifObjectsGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlbMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSlbMIBComplianceRev5.setDescription("The compliance statement for entities which implement the Cisco SLB MIB")

ciscoSlbMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 161, 3, 1, 7)
)
ciscoSlbMIBComplianceRev6.setObjects(
      *(("CISCO-SLB-MIB", "ciscoSlbStatsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpPasswordGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbServerFarmsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbRealServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbConnectionsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbStickyObjectsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpAgentGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbDfpRealGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifEnabledGroupRev2"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifGroupRev2"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspAgentGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspGroupGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspMemberGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspStatsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbSaspNotifGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualServersGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVirtualClientsGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerInfoGroupRev2"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerIPGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerNotifEnabledGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbVServerNotifGroup"),
        ("CISCO-SLB-MIB", "ciscoSlbNotifObjectsGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlbMIBComplianceRev6.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbMIBComplianceRev6.setDescription("The compliance statement for entities which implement the Cisco SLB MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SLB-MIB",
    **{"SlbServerString": SlbServerString,
       "SlbPasswordString": SlbPasswordString,
       "SlbConnectionState": SlbConnectionState,
       "SlbPredictor": SlbPredictor,
       "SlbRealServerState": SlbRealServerState,
       "SlbVirtualServState": SlbVirtualServState,
       "SlbVirtualService": SlbVirtualService,
       "SlbDfpAgentState": SlbDfpAgentState,
       "SlbSaspLBHealth": SlbSaspLBHealth,
       "SlbSaspRedundancy": SlbSaspRedundancy,
       "SlbSaspAgentState": SlbSaspAgentState,
       "SlbNatSetting": SlbNatSetting,
       "ciscoSlbMIB": ciscoSlbMIB,
       "ciscoSlbMIBObjects": ciscoSlbMIBObjects,
       "slbStats": slbStats,
       "slbStatsTable": slbStatsTable,
       "slbStatsTableEntry": slbStatsTableEntry,
       "slbEntity": slbEntity,
       "slbStatsUnassistedSwitchingPkts": slbStatsUnassistedSwitchingPkts,
       "slbStatsUnassistedSwitchingHCPks": slbStatsUnassistedSwitchingHCPks,
       "slbStatsAssistedSwitchingPkts": slbStatsAssistedSwitchingPkts,
       "slbStatsAssistedSwitchingHCPkts": slbStatsAssistedSwitchingHCPkts,
       "slbStatsCreatedConnections": slbStatsCreatedConnections,
       "slbStatsCreatedHCConnections": slbStatsCreatedHCConnections,
       "slbStatsEstablishedConnections": slbStatsEstablishedConnections,
       "slbStatsEstablishedHCConnections": slbStatsEstablishedHCConnections,
       "slbStatsDestroyedConnections": slbStatsDestroyedConnections,
       "slbStatsDestroyedHCConnections": slbStatsDestroyedHCConnections,
       "slbStatsReassignedConnections": slbStatsReassignedConnections,
       "slbStatsReassignedHCConnections": slbStatsReassignedHCConnections,
       "slbStatsZombies": slbStatsZombies,
       "slbStatsHCZombies": slbStatsHCZombies,
       "slbServerFarms": slbServerFarms,
       "slbServerFarmTable": slbServerFarmTable,
       "slbServerFarmTableEntry": slbServerFarmTableEntry,
       "slbServerFarmName": slbServerFarmName,
       "slbServerFarmPredictor": slbServerFarmPredictor,
       "slbServerFarmNat": slbServerFarmNat,
       "slbServerFarmNumberOfRealServers": slbServerFarmNumberOfRealServers,
       "slbServerFarmBindId": slbServerFarmBindId,
       "slbServerFarmRowStatus": slbServerFarmRowStatus,
       "slbRealServers": slbRealServers,
       "slbRealTable": slbRealTable,
       "slbRealTableEntry": slbRealTableEntry,
       "slbRealServerFarmName": slbRealServerFarmName,
       "slbRealIpAddress": slbRealIpAddress,
       "slbRealPort": slbRealPort,
       "slbRealState": slbRealState,
       "slbRealNumberOfConnections": slbRealNumberOfConnections,
       "slbRealNumberOfDummyConnections": slbRealNumberOfDummyConnections,
       "slbRealMaxConnections": slbRealMaxConnections,
       "slbRealAdminWeight": slbRealAdminWeight,
       "slbRealOperWeight": slbRealOperWeight,
       "slbRealMetric": slbRealMetric,
       "slbRealReassign": slbRealReassign,
       "slbRealRetryInterval": slbRealRetryInterval,
       "slbRealFailedConnections": slbRealFailedConnections,
       "slbRealFailedClients": slbRealFailedClients,
       "slbRealConsecutiveFails": slbRealConsecutiveFails,
       "slbRealTotalFails": slbRealTotalFails,
       "slbRealRowStatus": slbRealRowStatus,
       "slbRealTotalConnections": slbRealTotalConnections,
       "slbRealHCTotalConnections": slbRealHCTotalConnections,
       "slbVirtualServers": slbVirtualServers,
       "slbVirtualServerTable": slbVirtualServerTable,
       "slbVirtualServerTableEntry": slbVirtualServerTableEntry,
       "slbVirtualServerName": slbVirtualServerName,
       "slbVirtualServerState": slbVirtualServerState,
       "slbVirtualIndex": slbVirtualIndex,
       "slbVirtualIpAddress": slbVirtualIpAddress,
       "slbVirtualPort": slbVirtualPort,
       "slbVirtualProtocol": slbVirtualProtocol,
       "slbVirtualService": slbVirtualService,
       "slbVirtualAdvertise": slbVirtualAdvertise,
       "slbVirtualFarmName": slbVirtualFarmName,
       "slbVirtualDelayTimer": slbVirtualDelayTimer,
       "slbVirtualIdleTimer": slbVirtualIdleTimer,
       "slbVirtualStickyTimer": slbVirtualStickyTimer,
       "slbVirtualStickyGroup": slbVirtualStickyGroup,
       "slbVirtualSynguardCount": slbVirtualSynguardCount,
       "slbVirtualSynguardPeriod": slbVirtualSynguardPeriod,
       "slbVirtualRowStatus": slbVirtualRowStatus,
       "slbVirtualNumberOfConnections": slbVirtualNumberOfConnections,
       "slbVirtualTotalConnections": slbVirtualTotalConnections,
       "slbVirtualHCTotalConnections": slbVirtualHCTotalConnections,
       "slbVirtualMask": slbVirtualMask,
       "slbVServerInfoTable": slbVServerInfoTable,
       "slbVServerInfoTableEntry": slbVServerInfoTableEntry,
       "slbVServerIndex": slbVServerIndex,
       "slbVServerClassMap": slbVServerClassMap,
       "slbVServerPolicyMap": slbVServerPolicyMap,
       "slbVServerState": slbVServerState,
       "slbVServerStateChangeDescr": slbVServerStateChangeDescr,
       "slbVServerNumberOfConnections": slbVServerNumberOfConnections,
       "slbVServerTotalConnections": slbVServerTotalConnections,
       "slbVServerDroppedConnections": slbVServerDroppedConnections,
       "slbVServerClientPacketCounts": slbVServerClientPacketCounts,
       "slbVServerPacketCounts": slbVServerPacketCounts,
       "slbVServerClientByteCounts": slbVServerClientByteCounts,
       "slbVServerByteCounts": slbVServerByteCounts,
       "slbVServerMaxConnLimitDropCounts": slbVServerMaxConnLimitDropCounts,
       "slbVServerConnRateLimitDropCounts": slbVServerConnRateLimitDropCounts,
       "slbVServerBWRateLimitDropCounts": slbVServerBWRateLimitDropCounts,
       "slbVServerBandWidthRateLimitDropCounts": slbVServerBandWidthRateLimitDropCounts,
       "slbVServerL4Decisions": slbVServerL4Decisions,
       "slbVServerL7Decisions": slbVServerL7Decisions,
       "slbVServerEstablishedConnections": slbVServerEstablishedConnections,
       "slbVServerIPTable": slbVServerIPTable,
       "slbVServerIPTableEntry": slbVServerIPTableEntry,
       "slbVServerObjectIndex": slbVServerObjectIndex,
       "slbVServerIpAddressType": slbVServerIpAddressType,
       "slbVServerIpAddress": slbVServerIpAddress,
       "slbVServerIpMask": slbVServerIpMask,
       "slbVServerProtocol": slbVServerProtocol,
       "slbVServerPortLow": slbVServerPortLow,
       "slbVServerPortHigh": slbVServerPortHigh,
       "slbVServerStorageType": slbVServerStorageType,
       "slbVServerRowStatus": slbVServerRowStatus,
       "slbConnections": slbConnections,
       "slbConnectionTable": slbConnectionTable,
       "slbConnectionTableEntry": slbConnectionTableEntry,
       "slbConnectionIndex": slbConnectionIndex,
       "slbConnectionVirtualIpAddress": slbConnectionVirtualIpAddress,
       "slbConnectionVirtualPort": slbConnectionVirtualPort,
       "slbConnectionProtocol": slbConnectionProtocol,
       "slbConnectionClientIpAddr": slbConnectionClientIpAddr,
       "slbConnectionClientPort": slbConnectionClientPort,
       "slbConnectionState": slbConnectionState,
       "slbConnectionRealIpAddr": slbConnectionRealIpAddr,
       "slbConnectionServerPort": slbConnectionServerPort,
       "slbConnectionNumCacheEntries": slbConnectionNumCacheEntries,
       "slbConnectionSynCount": slbConnectionSynCount,
       "slbVirtualClients": slbVirtualClients,
       "slbVirtualClientTable": slbVirtualClientTable,
       "slbVirtualClientTableEntry": slbVirtualClientTableEntry,
       "slbVirtualClientIpAddress": slbVirtualClientIpAddress,
       "slbVirtualClientMask": slbVirtualClientMask,
       "slbVirtualClientExclude": slbVirtualClientExclude,
       "slbVirtualClientRowStatus": slbVirtualClientRowStatus,
       "slbStickyObjects": slbStickyObjects,
       "slbStickyObjectTable": slbStickyObjectTable,
       "slbStickyObjectTableEntry": slbStickyObjectTableEntry,
       "slbStickyObjectGroupId": slbStickyObjectGroupId,
       "slbStickyObjectClientIpAddress": slbStickyObjectClientIpAddress,
       "slbStickyObjectRealIpAddress": slbStickyObjectRealIpAddress,
       "slbStickyObjectConnectionCount": slbStickyObjectConnectionCount,
       "slbStickyObjectFtpControlCount": slbStickyObjectFtpControlCount,
       "slbStickyObjectRowStatus": slbStickyObjectRowStatus,
       "slbNotificationObjects": slbNotificationObjects,
       "cSlbVirtStateChangeNotifEnabled": cSlbVirtStateChangeNotifEnabled,
       "cSlbRealStateChangeNotifEnabled": cSlbRealStateChangeNotifEnabled,
       "cSlbVServerStateChangeNotifEnabled": cSlbVServerStateChangeNotifEnabled,
       "cSlbVirtualServerStateChangeNotifEnabled": cSlbVirtualServerStateChangeNotifEnabled,
       "cSlbRealServerStateChangeNotifEnabled": cSlbRealServerStateChangeNotifEnabled,
       "slbInetAddressType": slbInetAddressType,
       "slbInetAddress": slbInetAddress,
       "slbName": slbName,
       "slbPort": slbPort,
       "slbDfpPassword": slbDfpPassword,
       "slbDfpPasswordTable": slbDfpPasswordTable,
       "slbDfpPasswordTableEntry": slbDfpPasswordTableEntry,
       "slbDfpPasswordPending": slbDfpPasswordPending,
       "slbDfpPasswordTimeout": slbDfpPasswordTimeout,
       "slbDfpPasswordRowStatus": slbDfpPasswordRowStatus,
       "slbDfpAgents": slbDfpAgents,
       "slbDfpAgentTable": slbDfpAgentTable,
       "slbDfpAgentTableEntry": slbDfpAgentTableEntry,
       "slbDfpAgentIpAddress": slbDfpAgentIpAddress,
       "slbDfpAgentPort": slbDfpAgentPort,
       "slbDfpAgentState": slbDfpAgentState,
       "slbDfpAgentTimeout": slbDfpAgentTimeout,
       "slbDfpAgentRetryCount": slbDfpAgentRetryCount,
       "slbDfpAgentInterval": slbDfpAgentInterval,
       "slbDfpAgentRowStatus": slbDfpAgentRowStatus,
       "slbDfpReal": slbDfpReal,
       "slbDfpRealTable": slbDfpRealTable,
       "slbDfpRealTableEntry": slbDfpRealTableEntry,
       "slbDfpRealIpAddress": slbDfpRealIpAddress,
       "slbDfpRealProtocol": slbDfpRealProtocol,
       "slbDfpRealPort": slbDfpRealPort,
       "slbDfpRealBindId": slbDfpRealBindId,
       "slbDfpRealWeight": slbDfpRealWeight,
       "slbDfpRealRowStatus": slbDfpRealRowStatus,
       "slbSasp": slbSasp,
       "slbSaspTable": slbSaspTable,
       "slbSaspTableEntry": slbSaspTableEntry,
       "slbSaspIdentifier": slbSaspIdentifier,
       "slbSaspEnabled": slbSaspEnabled,
       "slbSaspHealth": slbSaspHealth,
       "slbSaspRedundancy": slbSaspRedundancy,
       "slbSaspMaxAgents": slbSaspMaxAgents,
       "slbSaspMaxLbWeight": slbSaspMaxLbWeight,
       "slbSaspAgents": slbSaspAgents,
       "slbSaspAgentTable": slbSaspAgentTable,
       "slbSaspAgentTableEntry": slbSaspAgentTableEntry,
       "slbSaspAgentIpAddressType": slbSaspAgentIpAddressType,
       "slbSaspAgentIpAddress": slbSaspAgentIpAddress,
       "slbSaspAgentPort": slbSaspAgentPort,
       "slbSaspAgentLabel": slbSaspAgentLabel,
       "slbSaspAgentState": slbSaspAgentState,
       "slbSaspAgentLastStateChange": slbSaspAgentLastStateChange,
       "slbSaspAgentRowStatus": slbSaspAgentRowStatus,
       "slbSaspGroups": slbSaspGroups,
       "slbSaspGroupTable": slbSaspGroupTable,
       "slbSaspGroupTableEntry": slbSaspGroupTableEntry,
       "slbSaspGroupName": slbSaspGroupName,
       "slbSaspGroupRowStatus": slbSaspGroupRowStatus,
       "slbSaspMembers": slbSaspMembers,
       "slbSaspMemberTable": slbSaspMemberTable,
       "slbSaspMemberTableEntry": slbSaspMemberTableEntry,
       "slbSaspMemberIpAddressType": slbSaspMemberIpAddressType,
       "slbSaspMemberIpAddress": slbSaspMemberIpAddress,
       "slbSaspMemberPort": slbSaspMemberPort,
       "slbSaspMemberProtocol": slbSaspMemberProtocol,
       "slbSaspMemberSaspWeight": slbSaspMemberSaspWeight,
       "slbSaspMemberConfidentWeight": slbSaspMemberConfidentWeight,
       "slbSaspMemberConvertedWeight": slbSaspMemberConvertedWeight,
       "slbSaspMemberDefaultWeight": slbSaspMemberDefaultWeight,
       "slbSaspMemberWeightChanges": slbSaspMemberWeightChanges,
       "slbSaspMemberLastWeightChange": slbSaspMemberLastWeightChange,
       "slbSaspMemberRowStatus": slbSaspMemberRowStatus,
       "slbSaspStats": slbSaspStats,
       "slbSaspStatsTable": slbSaspStatsTable,
       "slbSaspStatsTableEntry": slbSaspStatsTableEntry,
       "slbSaspStatsTxRegMsgs": slbSaspStatsTxRegMsgs,
       "slbSaspStatsTxDeregMsgs": slbSaspStatsTxDeregMsgs,
       "slbSaspStatsTxGetWeightMsgs": slbSaspStatsTxGetWeightMsgs,
       "slbSaspStatsTxSetLBStateMsgs": slbSaspStatsTxSetLBStateMsgs,
       "slbSaspStatsTxSetMemStateMsgs": slbSaspStatsTxSetMemStateMsgs,
       "slbSaspStatsRxSendWeightMsgs": slbSaspStatsRxSendWeightMsgs,
       "slbSaspStatsRxRegMsgs": slbSaspStatsRxRegMsgs,
       "slbSaspStatsRxDeregMsgs": slbSaspStatsRxDeregMsgs,
       "slbSaspStatsRxGetWeightMsgs": slbSaspStatsRxGetWeightMsgs,
       "slbSaspStatsRxSetLBStateMsgs": slbSaspStatsRxSetLBStateMsgs,
       "slbSaspStatsRxSetMemStateMsgs": slbSaspStatsRxSetMemStateMsgs,
       "ciscoSlbMIBNotificationPrefix": ciscoSlbMIBNotificationPrefix,
       "ciscoSlbMIBNotifications": ciscoSlbMIBNotifications,
       "ciscoSlbVirtualStateChange": ciscoSlbVirtualStateChange,
       "ciscoSlbRealStateChange": ciscoSlbRealStateChange,
       "ciscoSlbSaspStateChange": ciscoSlbSaspStateChange,
       "ciscoSlbSaspAgentStateChange": ciscoSlbSaspAgentStateChange,
       "ciscoSlbVServerStateChange": ciscoSlbVServerStateChange,
       "ciscoSlbVServerVIPStateChange": ciscoSlbVServerVIPStateChange,
       "ciscoSlbVirtualServerStateChange": ciscoSlbVirtualServerStateChange,
       "ciscoSlbRealServerStateChange": ciscoSlbRealServerStateChange,
       "ciscoSlbMIBConformance": ciscoSlbMIBConformance,
       "ciscoSlbMIBCompliances": ciscoSlbMIBCompliances,
       "ciscoSlbMIBCompliance": ciscoSlbMIBCompliance,
       "ciscoSlbMIBComplianceRev1": ciscoSlbMIBComplianceRev1,
       "ciscoSlbMIBComplianceRev2": ciscoSlbMIBComplianceRev2,
       "ciscoSlbMIBComplianceRev3": ciscoSlbMIBComplianceRev3,
       "ciscoSlbMIBComplianceRev4": ciscoSlbMIBComplianceRev4,
       "ciscoSlbMIBComplianceRev5": ciscoSlbMIBComplianceRev5,
       "ciscoSlbMIBComplianceRev6": ciscoSlbMIBComplianceRev6,
       "ciscoSlbMIBGroups": ciscoSlbMIBGroups,
       "ciscoSlbStatsGroup": ciscoSlbStatsGroup,
       "ciscoSlbServerFarmsGroup": ciscoSlbServerFarmsGroup,
       "ciscoSlbRealServersGroup": ciscoSlbRealServersGroup,
       "ciscoSlbVirtualServersGroup": ciscoSlbVirtualServersGroup,
       "ciscoSlbConnectionsGroup": ciscoSlbConnectionsGroup,
       "ciscoSlbVirtualClientsGroup": ciscoSlbVirtualClientsGroup,
       "ciscoSlbStickyObjectsGroup": ciscoSlbStickyObjectsGroup,
       "ciscoSlbDfpPasswordGroup": ciscoSlbDfpPasswordGroup,
       "ciscoSlbDfpAgentGroup": ciscoSlbDfpAgentGroup,
       "ciscoSlbDfpRealGroup": ciscoSlbDfpRealGroup,
       "ciscoSlbNotifEnabledGroup": ciscoSlbNotifEnabledGroup,
       "ciscoSlbVirtualServersAddGroup": ciscoSlbVirtualServersAddGroup,
       "ciscoSlbNotifGroup": ciscoSlbNotifGroup,
       "ciscoSlbSaspGroup": ciscoSlbSaspGroup,
       "ciscoSlbSaspAgentGroup": ciscoSlbSaspAgentGroup,
       "ciscoSlbSaspGroupGroup": ciscoSlbSaspGroupGroup,
       "ciscoSlbSaspMemberGroup": ciscoSlbSaspMemberGroup,
       "ciscoSlbSaspStatsGroup": ciscoSlbSaspStatsGroup,
       "ciscoSlbSaspNotifGroup": ciscoSlbSaspNotifGroup,
       "ciscoSlbVServerInfoGroup": ciscoSlbVServerInfoGroup,
       "ciscoSlbVServerIPGroup": ciscoSlbVServerIPGroup,
       "ciscoSlbVServerNotifEnabledGroup": ciscoSlbVServerNotifEnabledGroup,
       "ciscoSlbVServerNotifGroup": ciscoSlbVServerNotifGroup,
       "ciscoSlbNotifObjectsGroup": ciscoSlbNotifObjectsGroup,
       "ciscoSlbNotifEnabledGroupRev2": ciscoSlbNotifEnabledGroupRev2,
       "ciscoSlbNotifGroupRev2": ciscoSlbNotifGroupRev2,
       "ciscoSlbVServerInfoGroupRev1": ciscoSlbVServerInfoGroupRev1,
       "ciscoSlbVServerInfoGroupRev2": ciscoSlbVServerInfoGroupRev2}
)
