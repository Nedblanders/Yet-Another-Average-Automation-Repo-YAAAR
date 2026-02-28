# SNMP MIB module (CISCO-CEF-TC) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CEF-TC.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:47 2026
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

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoCefTextualConventions = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 493)
)
if mibBuilder.loadTexts:
    ciscoCefTextualConventions.setRevisions(
        ("2005-09-30 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCefTextualConventions.setLastUpdated("200509300000Z")
if mibBuilder.loadTexts:
    ciscoCefTextualConventions.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCefTextualConventions.setContactInfo("Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-cef@cisco.com")
if mibBuilder.loadTexts:
    ciscoCefTextualConventions.setDescription("This MIB module defines Textual Conventions and OBJECT-IDENTITIES for use in documents defining management information base (MIBs) modules for managing Cisco Express Forwarding (CEF).")


# Types definitions


# TEXTUAL-CONVENTIONS



class CefIpVersion(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ipv4", 1),
          ("ipv6", 2))
    )

    if mibBuilder.loadTexts:
        description = "The version of CEF IP forwarding."


class CefAdjLinkType(TextualConvention, Integer32):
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
        *(("ipv4", 1),
          ("ipv6", 2),
          ("mpls", 3),
          ("raw", 4),
          ("unknown", 5))
    )

    if mibBuilder.loadTexts:
        description = "Link type for the adjacency. The adjacency link type identifies protocol stack on neighbour device which will process packets fed through adjacency."


class CefAdjacencySource(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("atom", 0),
          ("linkRawAdj", 1),
          ("ipPseudowireAdj", 2),
          ("arp", 3),
          ("p2pAdj", 4),
          ("frMap", 5),
          ("atmPVC", 6),
          ("atmSVC", 7),
          ("atmTVC", 8),
          ("nbma", 9),
          ("mpoa", 10),
          ("atmBundle", 11),
          ("lec", 12),
          ("nhrp", 13),
          ("ipv6ND", 14),
          ("cmcc", 15),
          ("ipv6SixtoFourTunnel", 16),
          ("ipv6IsaTapTunnel", 17),
          ("ipv6AutoTunnel", 18),
          ("fibLc", 19),
          ("virtual", 20),
          ("multicast", 21),
          ("unknown", 22))
    )
    if mibBuilder.loadTexts:
        description = "The mechanism by which the adjacency is learned. As the mechanism of learning the adjacency can be multiple (e.g. 'arp' and 'atmPVC'), hence the value of this object represents the bit mask of adjacency sources."


class CefPathType(TextualConvention, Integer32):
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
        *(("receive", 1),
          ("connectedPrefix", 2),
          ("attachedPrefix", 3),
          ("attachedHost", 4),
          ("attachedNexthop", 5),
          ("recursiveNexthop", 6),
          ("adjacencyPrefix", 7),
          ("specialPrefix", 8),
          ("unknown", 9))
    )

    if mibBuilder.loadTexts:
        description = "Type of the CEF Path. receive(1) : path for the address configured on any of the interface in the device. connectedPrefix(2) : connected prefix path attachedPrefix(3) : attached prefix path attachedHost(4) : attached host path attachedNexthop(5) : attached next hop path recursiveNexthop(6) : recursive next hop path adjacencyPrefix(7) : adjacency prefix path specialPrefix(8) : special prefix path unknown(9): : unknown path ."


class CefPrefixSearchState(TextualConvention, Integer32):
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
        *(("running", 1),
          ("matchFound", 2),
          ("noMatchFound", 3))
    )

    if mibBuilder.loadTexts:
        description = "The state of prefix search operation. The description of each state is given below: running(1) : this state signifies that a prefix search request is running. matchFound(2) : this state signifies that a prefix search request is completed and a prefix match has been found. noMatchFound(3) : this state signifies that a prefix search request is completed and a prefix match has not been found. "


class CefForwardingElementSpecialType(TextualConvention, Integer32):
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
        *(("illegal", 1),
          ("punt", 2),
          ("drop", 3),
          ("discard", 4),
          ("null", 5),
          ("glean", 6),
          ("unresolved", 7),
          ("noRoute", 8),
          ("none", 9))
    )

    if mibBuilder.loadTexts:
        description = "Type of special forwarding element illegal(1) : illegal special forwarding element. the packet will be dropped. punt(2) : the packet will be punted to the next switching path drop(3) : not supported for Destination IP to next hop interface and the packet will be dropped discard(4) : the packet is for Destination IP through next hop interface and it will be discarded null(5) : the packet is for Destination IP to null0, it will be dropped glean(6) : an attempt will be made to complete the encapsulation string through address resolution unResolved(7): unresolved forwarding element. the packet will be dropped unconditionally. noRoute(8) : no route forwarding element. This forwarding element will result in rate limited punts to the next switching path(to generate ICMP no route message) none(9) : not a special forwarding element and the value of this object should be ignored "


class CefMplsLabelList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "This contains a list of MPLS Labels, each separated by the ';' (semi-colon) character. MPLS Label values are in accordance with the MplsLabel TEXTUAL-CONVENTION defined in the MPLS-TC-MIB. The following is en example containing two MPLS labels: 4294;100 An empty string value for this object indicates no MPLS Labels in this list. "


class CefAdminStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )

    if mibBuilder.loadTexts:
        description = "Admin status of CEF. The admin status of CEF may differ from the oper status of CEF depending upon the success of the admin operation."


class CefOperStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )

    if mibBuilder.loadTexts:
        description = "Operational status of CEF."


class CefFailureReason(TextualConvention, Integer32):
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
        *(("none", 1),
          ("mallocFailure", 2),
          ("hwFailure", 3),
          ("keepaliveFailure", 4),
          ("noMsgBuffer", 5),
          ("invalidMsgSize", 6),
          ("internalError", 7))
    )

    if mibBuilder.loadTexts:
        description = "Reason of CEF Failure: none(1) : no failure mallocFailure(2) : memory allocation failed for CEF hwFailure(3) : hardware interface failure for CEF keepaliveFailure(4) : keepalive was not received from the CEF peer entity noMsgBuffer(5) : message buffers were exhausted while preparing IPC message to be sent to the CEF peer entity invalidMsgSize(6) : IPC message was received with invalid size from the CEF peer entity internalError(7) : Some other internal error was detected for CEF "


class CefCCType(TextualConvention, Integer32):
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
              13)
        )
    )
    namedValues = NamedValues(
        *(("lcDetect", 1),
          ("scanFibLcRp", 2),
          ("scanFibRpLc", 3),
          ("scanRibFib", 4),
          ("scanFibRib", 5),
          ("scanFibHwSw", 6),
          ("scanFibSwHw", 7),
          ("fullScanRibFib", 8),
          ("fullScanFibRib", 9),
          ("fullScanFibRpLc", 10),
          ("fullScanFibLcRp", 11),
          ("fullScanFibHwSw", 12),
          ("fullScanFibSwHw", 13))
    )

    if mibBuilder.loadTexts:
        description = "Type of the consistency checker. lcDetect : This is an active consistency checker which is triggered when a packet cannot be forwarded because the prefix is not in the forwarding table. It Detects missing prefixes on the linecard CEF database by sending the missing prefixes to the RP. scanFibLcRp : This is an passive consistency checker which performs a passive scan check of the table on the line card. This consistency checker operates on the line card by examining the FIB table for a configurable time period and sending the next n prefixes to the RP. scanFibRpLc : This is an passive consistency checker which performs a passive scan check of RP by examining the FIB table for a configurable period and sending the next n prefixes to the line card. scanRibFib : This is an passive consistency checker which compares routing information base (RIB) to the FIB table at a configurable interval and provides the number of entries missing from the FIB table. scanFibRib : This is an passive consistency checker which compares FIB Tables to the routing information base (RIB) at a configurable interval and provides the number of entries missing from the FIB table. scanFibHwSw : This is an passive consistency checker which compares FIB Tables in hardware to the FIB Tables in RP. scanFibSwHw : This is an passive consistency checker which compares FIB Tables in RP to the FIB Tables in hardware. fullScanRibFib : This is an active consistency checker which is triggered by Management Station request. It compares the entire routing information base (RIB) to the FIB table and provide the number of entries missing from the FIB Table. fullScanFibRib : This is an active consistency checker which is triggered by Management Station request. It compares the FIB table to the routing information base (RIB) and provide the number of entries missing from the FIB Table. fullScanFibRpLc : This is an active consistency checker which is triggered by Management Station request. It compares the RP FIB Table with FIB Table on each LC and report inconsistencies. fullScanFibLcRp : This is an active consistency checker which is triggered by Management Station request. It compares the Fib Table on LC with FIB table on RP and report inconsistencies. fullScanFibHwSw : This is an active consistency checker which is triggered by Management Station request. It compares the Fib Table in hardware with FIB table in RP and report inconsistencies. fullScanFibSwHw : This is an active consistency checker which is triggered by Management Station request. It compares the Fib Table in RP with FIB table in hardware and report inconsistencies."


class CefCCAction(TextualConvention, Integer32):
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
        *(("ccActionStart", 1),
          ("ccActionAbort", 2),
          ("ccActionNone", 3))
    )

    if mibBuilder.loadTexts:
        description = "The action to be performed for the consistency checkers. ccActionStart(1) : start the Consistency checker operation. ccActionAbort(2) : abort the Consistency checker operation. After aborting, the active process must recover. This can take some time, and during this period, the scan cannot be restarted. ccActionNone(3) : no operation is being performed on consistency checkers. "


class CefCCStatus(TextualConvention, Integer32):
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
        *(("ccStatusIdle", 1),
          ("ccStatusRunning", 2),
          ("ccStatusDone", 3))
    )

    if mibBuilder.loadTexts:
        description = "The status of consistency checker operation. The description of each state is given below: ccStatusIdle(1) : this state signifies that no consistency checker request is being performed. ccStatusRunning(2) : this state signifies that consistency checker request is in progress. ccStatusDone(3) : this state signifies that consistency checker request is over. "


# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CEF-TC",
    **{"CefIpVersion": CefIpVersion,
       "CefAdjLinkType": CefAdjLinkType,
       "CefAdjacencySource": CefAdjacencySource,
       "CefPathType": CefPathType,
       "CefPrefixSearchState": CefPrefixSearchState,
       "CefForwardingElementSpecialType": CefForwardingElementSpecialType,
       "CefMplsLabelList": CefMplsLabelList,
       "CefAdminStatus": CefAdminStatus,
       "CefOperStatus": CefOperStatus,
       "CefFailureReason": CefFailureReason,
       "CefCCType": CefCCType,
       "CefCCAction": CefCCAction,
       "CefCCStatus": CefCCStatus,
       "ciscoCefTextualConventions": ciscoCefTextualConventions}
)
