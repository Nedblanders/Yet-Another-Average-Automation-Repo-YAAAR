# SNMP MIB module (CISCO-ITP-XUA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-XUA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:41:08 2026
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

(cItpSpCLLICode,) = mibBuilder.importSymbols(
    "CISCO-ITP-SP-MIB",
    "cItpSpCLLICode")

(CItpTcNetworkName,
 CItpTcPointCode,
 CItpTcQos,
 CItpTcServiceIndicator,
 CItpTcSubSystemNumber,
 CItpTcXuaName) = mibBuilder.importSymbols(
    "CISCO-ITP-TC-MIB",
    "CItpTcNetworkName",
    "CItpTcPointCode",
    "CItpTcQos",
    "CItpTcServiceIndicator",
    "CItpTcSubSystemNumber",
    "CItpTcXuaName")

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

ciscoItpXuaMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253)
)
if mibBuilder.loadTexts:
    ciscoItpXuaMIB.setRevisions(
        ("2008-06-09 00:00",
         "2008-05-08 00:00",
         "2008-01-04 00:00",
         "2007-09-06 00:00",
         "2004-06-14 00:00",
         "2003-08-27 00:00",
         "2003-02-19 00:00",
         "2002-04-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoItpXuaMIB.setLastUpdated("200806090000Z")
if mibBuilder.loadTexts:
    ciscoItpXuaMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoItpXuaMIB.setContactInfo("Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoItpXuaMIB.setDescription("The MIB for MTP3 User Adaptation (M3UA) and SCCP User Adaptation (SUA) for Cisco's IP Transfer Point (ITP) implementation. The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides function similar to SS7 signaling point. The relevant ITU documents describing this technology is the ITU Q series, including ITU Q.700: Introduction to CCITT Signaling System No. 7 and ITU Q.701 Functional description of the message transfer part (MTP) of Signaling System No. 7. The relevent information about M3UA and SUA is available at the IETF: http://www.ietf.org/html.charters/sigtran-charter.html This MIB consists of the following tables: M3UA/SUA (XUA) Instance Table M3UA/SUA (XUA) Instance Local IP Table Signaling Gateway Mate Table Signaling Gateway Mate Remote IP Table Application Server Process (ASP) Table Application Server Process (ASP) Remote IP Table Application Server Process (ASP) Statistics Table Application Server (AS) Table ASP-AS Table ASRoute Table ASRouteAs Table Abbreviations: AS - Application Server ASP - Application Server Process ASPAC - ASP ACtive message ASPDN - ASP Down message ASPIA - ASP InActive message ASPUP - ASP UP message CIC - Circuit Identifier Code for ISUP CLLI - Common Language Location Codes DPC - Destination Point Code DAUD - Destination AUDit DAVA - Destination AVAilable DUNA - Destination UNAvailable DUPU - Destination User Part Unavailable ERR - Error message GTT - Global Title Translation HLR - Home Location Registry ISDN - Integrated Services Digital Network ISUP - ISDN User Part M3UA - MTP3 User Adaptation MGC - Media Gateway Controller used in VoIP MSU - Message Signal Unit MTP - Message Transport Protocol MTP2 - Layer 2 of Message Transport Protocol MTP3 - Layer 3 of Message Transport Protocol NMS - Network Management System OPC - Originating Point Code PC - Point Code QOS - Quality Of Service SCCP - Signaling Connection Control Part SCP - Service Control Point (SS7) SCON - Signaling link CONgestion SCON0 - Signaling link CONgestion level 0 (no congestion) SCON1 - Signaling link CONgestion level 1 SCON2 - Signaling link CONgestion level 2 SCON3 - Signaling link CONgestion level 3 SG - Signaling Gateway SGM - Signaling Gateway Mate SGMP - Signaling Gateway Mated Protocol SCTP - Stream Transmission Protocol(RFC 2960) SI - Signaling Indicator SIO - Service Indicator Octet (SS7) SNMM - Signaling Network Management Message SSN - Subsystem Number for SCCP SUA - SCCP User Adaptation TUP - Telephone User Part TT - Title Translation VIP - Versatile Interface Processor XUA - M3UA, SUA or SGMP Brief description: The Signaling Gateway (SG) on the ITP receives the SS7 Message Signal Units(MSUs), converts them to M3UA/SUA messages and routes them to the ASPs over SCTP/IP association. The routing of the message depends on the routing information present in the message and the routing keys configured as part of the ASes. There can be one or more instances of M3UA/SUA at the SG. These instances are identified by a unique port number. Each of these instances can have one or more IP addresses which form 'local' end of the multi-homing SCTP association. The Application Server Process (ASP) is a remote entity which has its own port number and one or more IP addresses to form the 'remote' end of the multi-homing SCTP association. Examples of ASPs are MGCs, IP SCPs or IP HLRs. Application Server (AS), as described in section '1.2 Terminology' of M3UA/SUA draft, is a logical entity serving a specific Routing Key. An example of an AS is a virtual switch element handling all call processing for a unique range of PSTN trunks, identified by an SS7 SIO/DPC/OPC/CIC_range. Another example is a virtual database element, handling all HLR transactions for a particular SS7 DPC/OPC/SCCP_SSN combination. The AS contains a set of one or more unique ASPs of which one or more is normally actively processing traffic. Note that there is a 1:1 relationship between an AS and a Routing Key. An ASP can serve one or more ASes and an AS can have one or more ASPs. An ASP while serving an AS can be active, inactive or down. When one or more ASPs for an AS is active, the AS is active. When all ASPs for an AS are inactive, the AS is inactive. The state of the AS is maintained in one object, whereas, the state of an ASP is maintained for each AS that it serves in ASP-AS table. The SGs are always deployed in mated pairs to provide high availability and redundancy. The SG mates exchange the state of ASes. When an AS is down on one SG, it can route the SS7 message to its mate which can properly route that SS7 message.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CItpXuaProtocol(TextualConvention, Integer32):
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
        *(("m3ua", 1),
          ("sua", 2),
          ("sgmp", 3))
    )

    if mibBuilder.loadTexts:
        description = "The possible protocol types supported by AS or ASP 'm3ua' : The protocol is M3UA. 'sua' : The protocol is SUA. 'sgmp' : The protocol is Signaling Gateway Mated Protocol (SGMP)."


class CItpXuaTrafMode(TextualConvention, Integer32):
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
        *(("overRide", 1),
          ("loadBind", 2),
          ("loadRndRobin", 3),
          ("broadcast", 4),
          ("undefined", 5))
    )

    if mibBuilder.loadTexts:
        description = "The possible traffic modes supported by AS 'overRide' : In override mode, one ASP takes over all traffic for the AS, possibly overriding any currently active ASP in the AS. 'broadcast' : In broadcast mode, every active ASP receives the same message. 'loadBind' : In loadshare bindings mode, an ASP shares in the traffic distribution with any other currently active ASPs based on ASP bindings. 'loadRndRobin' : In loadshare round-robin mode, an ASP shares in the traffic distribution with any other currently active ASPs using a roundrobin algorithm. 'undefined' : The traffic mode is not defined. The first ASP that becomes active will define the traffic mode."
    if mibBuilder.loadTexts:
        reference = "3.7.1 ASP Active in RFC 3332 and 3.9.11 Traffic Mode Type in SUA draft."


class CItpXuaAsState(TextualConvention, Integer32):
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
        *(("down", 1),
          ("inactive", 2),
          ("active", 3),
          ("pending", 4),
          ("undefined", 5))
    )

    if mibBuilder.loadTexts:
        description = "The possible AS states 'down' : The AS is unavailable. This state implies that all ASPs that are serving this AS are in the 'down' state. Initially the AS will be in this state. 'inactive' : The AS is available but no application traffic is active (i.e., one or more ASPs are in the inactive state, but none in the active state). 'active' : The AS is available and application traffic is active. This state implies that at least one ASP is in the active state. 'pending' : An active ASP has transitioned to inactive or down and it was the last remaining active ASP serving the AS. Depending on the recovery timer and an ASP becoming active this AS moves to active, inactive, or down state. 'undefined' : The AS state is not known or undefined."
    if mibBuilder.loadTexts:
        reference = "4.3.2 AS States in M3UA/SUA draft."


class CItpXuaAspState(TextualConvention, Integer32):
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
        *(("down", 1),
          ("inactive", 2),
          ("active", 3),
          ("undefined", 4))
    )

    if mibBuilder.loadTexts:
        description = "The possible ASP states 'down' : The remote peer at the ASP is unavailable and/or the related SCTP association is down. Initially all ASPs will be in this state. 'inactive' : The remote peer at the ASP is available (and the related SCTP association is up) but application traffic is stopped. In this state the ASP should not be sent any DATA or SNMM messages for the AS for which the ASP is inactive. 'active' : The remote peer at the ASP is available and application traffic is active. 'undefined' : The state of the remote peer at the ASP is not known or undefined."
    if mibBuilder.loadTexts:
        reference = "4.3.1 ASP States in M3UA/SUA draft."


class CItpXuaRouteState(TextualConvention, Integer32):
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
        *(("unknown", 1),
          ("avail", 2),
          ("restr", 3),
          ("unavail", 4),
          ("deleted", 5))
    )

    if mibBuilder.loadTexts:
        description = "The possible ASRoute states 'unknown' : The state of the ASRoute is unknown. 'avail' : The ASRoute is available for routing data. 'restr' : The ASRoute is restricted due to congestion. 'unavail' : The ASRoute is not available for data. 'deleted' : The ASRoute is deleted."


class CItpXuaAssocState(TextualConvention, Integer32):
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
        *(("undefined", 1),
          ("closed", 2),
          ("established", 3),
          ("failed", 4),
          ("termPend", 5))
    )

    if mibBuilder.loadTexts:
        description = "The possible XUA ASP SCTP Association States 'undefined' : The association state is not known or undefined. 'closed' : The association is closed. 'established' : The association is established with remote end 'failed' : The association has failed. 'termPend' : The association has terminated and waiting pending ack."


class CItpXuaRemoteIpDestState(TextualConvention, Integer32):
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
        *(("undefined", 1),
          ("inactive", 2),
          ("active", 3))
    )

    if mibBuilder.loadTexts:
        description = "The possible remote IP destination states 'undefined' : The state of the remote ip interface is not known or undefined. 'inactive' : The remote ip address of the ASP is not reachable. 'active' : The remote ip address of the ASP is available."


# MIB Managed Objects in the order of their OIDs

_CiscoItpXuaMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoItpXuaMIBNotifs = _CiscoItpXuaMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 0)
)
_CiscoItpXuaMIBObjects_ObjectIdentity = ObjectIdentity
ciscoItpXuaMIBObjects = _CiscoItpXuaMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1)
)
_CItpXuaScalars_ObjectIdentity = ObjectIdentity
cItpXuaScalars = _CItpXuaScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 1)
)
_CItpXuaInstConfigLastChanged_Type = TimeTicks
_CItpXuaInstConfigLastChanged_Object = MibScalar
cItpXuaInstConfigLastChanged = _CItpXuaInstConfigLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 1, 1),
    _CItpXuaInstConfigLastChanged_Type()
)
cItpXuaInstConfigLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaInstConfigLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstConfigLastChanged.setDescription("The value of system timestamp at the time of the last creation or deletion of an entry in the cItpXuaInstTable. This value can be used to prevent unnecessary walks of the XUA Instance Table.")
_CItpXuaSgmConfigLastChanged_Type = TimeTicks
_CItpXuaSgmConfigLastChanged_Object = MibScalar
cItpXuaSgmConfigLastChanged = _CItpXuaSgmConfigLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 1, 2),
    _CItpXuaSgmConfigLastChanged_Type()
)
cItpXuaSgmConfigLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaSgmConfigLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmConfigLastChanged.setDescription("The value of system timestamp at the time of the last creation or deletion of an entry in the cItpXuaSgmTable. This value can be used to prevent unnecessary walks of the XUA SG Mate Table.")
_CItpXuaAspConfigLastChanged_Type = TimeTicks
_CItpXuaAspConfigLastChanged_Object = MibScalar
cItpXuaAspConfigLastChanged = _CItpXuaAspConfigLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 1, 3),
    _CItpXuaAspConfigLastChanged_Type()
)
cItpXuaAspConfigLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspConfigLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspConfigLastChanged.setDescription("The value of system timestamp at the time of the last creation or deletion of an entry in the cItpXuaAspTable. This value can be used to prevent unnecessary walks of the XUA ASP Table.")
_CItpXuaAsConfigLastChanged_Type = TimeTicks
_CItpXuaAsConfigLastChanged_Object = MibScalar
cItpXuaAsConfigLastChanged = _CItpXuaAsConfigLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 1, 4),
    _CItpXuaAsConfigLastChanged_Type()
)
cItpXuaAsConfigLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsConfigLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsConfigLastChanged.setDescription("The value of system timestamp at the time of the last creation or deletion of an entry in the cItpXuaAsTable. This value can be used to prevent unnecessary walks of the XUA AS Table.")


class _CItpXuaStateChangeNotifEnabled_Type(TruthValue):
    """Custom type cItpXuaStateChangeNotifEnabled based on TruthValue"""
    defaultValue = 2


_CItpXuaStateChangeNotifEnabled_Type.__name__ = "TruthValue"
_CItpXuaStateChangeNotifEnabled_Object = MibScalar
cItpXuaStateChangeNotifEnabled = _CItpXuaStateChangeNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 1, 5),
    _CItpXuaStateChangeNotifEnabled_Type()
)
cItpXuaStateChangeNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpXuaStateChangeNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaStateChangeNotifEnabled.setDescription("The State notification truth value. 'true' Indicates that the notification generation is enabled for ASP state changes, AS state changes, SG Mate state changes, ASP Congestion Level change and SG Mate Congestion Level change. 'false' Indicates that the notification generation is disabled for ASP state change, AS state, SG Mate state change, ASP Congestion Level change and SG Mate Congestion Level change.")
_CItpXuaInst_ObjectIdentity = ObjectIdentity
cItpXuaInst = _CItpXuaInst_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 2)
)
_CItpXuaInstTable_Object = MibTable
cItpXuaInstTable = _CItpXuaInstTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cItpXuaInstTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstTable.setDescription("A table of M3UA/SUA/SGMP instances. There can be multiple M3UA or SUA instances on a given Signaling Gateway. Each instance is uniquely identified by the port number. The local port number of the ASP (cItpXuaAspLocalPort) matches with the port number of the instance (cItpXuaInstPort). Also for a given instance, there can be multiple local IP addresses which are used for the multi-homing feature of the SCTP associations. There can only be one instance of SGMP. M3UA or SUA instances can be offloaded to a VIP on a 7500 platform. When an instance is offloaded, all ASPs that belong to that instance are also offloaded. Entries are added to this table via cItpXuaInstRowStatus in accordance with the RowStatus convention.")
_CItpXuaInstTableEntry_Object = MibTableRow
cItpXuaInstTableEntry = _CItpXuaInstTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 2, 1, 1)
)
cItpXuaInstTableEntry.setIndexNames(
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaInstPort"),
)
if mibBuilder.loadTexts:
    cItpXuaInstTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstTableEntry.setDescription("A list of XUA instance attributes.")
_CItpXuaInstPort_Type = InetPortNumber
_CItpXuaInstPort_Object = MibTableColumn
cItpXuaInstPort = _CItpXuaInstPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 2, 1, 1, 1),
    _CItpXuaInstPort_Type()
)
cItpXuaInstPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpXuaInstPort.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstPort.setDescription("The local SCTP port for the XUA instance. The value zero is not allowed.")
_CItpXuaInstProtocol_Type = CItpXuaProtocol
_CItpXuaInstProtocol_Object = MibTableColumn
cItpXuaInstProtocol = _CItpXuaInstProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 2, 1, 1, 2),
    _CItpXuaInstProtocol_Type()
)
cItpXuaInstProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaInstProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstProtocol.setDescription("The protocol of the XUA instance.")


class _CItpXuaInstShut_Type(TruthValue):
    """Custom type cItpXuaInstShut based on TruthValue"""
    defaultValue = 2


_CItpXuaInstShut_Type.__name__ = "TruthValue"
_CItpXuaInstShut_Object = MibTableColumn
cItpXuaInstShut = _CItpXuaInstShut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 2, 1, 1, 3),
    _CItpXuaInstShut_Type()
)
cItpXuaInstShut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaInstShut.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstShut.setDescription("The XUA Instance Shut truth value. 'true' Indicates that the XUA Instance has been shutdown by an administrative action. 'false' Indicates that the XUA Instance is not shutdown.")


class _CItpXuaInstActiveASPs_Type(Gauge32):
    """Custom type cItpXuaInstActiveASPs based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CItpXuaInstActiveASPs_Type.__name__ = "Gauge32"
_CItpXuaInstActiveASPs_Object = MibTableColumn
cItpXuaInstActiveASPs = _CItpXuaInstActiveASPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 2, 1, 1, 4),
    _CItpXuaInstActiveASPs_Type()
)
cItpXuaInstActiveASPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaInstActiveASPs.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstActiveASPs.setDescription("The number of ASPs connected to this instance.")
_CItpXuaInstRowStatus_Type = RowStatus
_CItpXuaInstRowStatus_Object = MibTableColumn
cItpXuaInstRowStatus = _CItpXuaInstRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 2, 1, 1, 5),
    _CItpXuaInstRowStatus_Type()
)
cItpXuaInstRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaInstRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cItpXuaInstTable following the RowStatus textual convention.")


class _CItpXuaInstOffload_Type(TruthValue):
    """Custom type cItpXuaInstOffload based on TruthValue"""
    defaultValue = 2


_CItpXuaInstOffload_Type.__name__ = "TruthValue"
_CItpXuaInstOffload_Object = MibTableColumn
cItpXuaInstOffload = _CItpXuaInstOffload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 2, 1, 1, 6),
    _CItpXuaInstOffload_Type()
)
cItpXuaInstOffload.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaInstOffload.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstOffload.setDescription("The XUA Instance Offload truth value. 'true' Indicates that the XUA Instance has been offloaded to a VIP in the slot specified by cItpXuaInstOffloadSlot object. 'false' Indicates that the XUA Instance is not offloaded.")


class _CItpXuaInstOffloadSlot_Type(Unsigned32):
    """Custom type cItpXuaInstOffloadSlot based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_CItpXuaInstOffloadSlot_Type.__name__ = "Unsigned32"
_CItpXuaInstOffloadSlot_Object = MibTableColumn
cItpXuaInstOffloadSlot = _CItpXuaInstOffloadSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 2, 1, 1, 7),
    _CItpXuaInstOffloadSlot_Type()
)
cItpXuaInstOffloadSlot.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaInstOffloadSlot.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstOffloadSlot.setDescription("When the XUA instance is offloaded to a VIP (i.e. cItpXuaInstOffload is true), this object specifies the slot number for the VIP. Otherwise, this object is not defined.")


class _CItpXuaInstOffProcNumber_Type(Unsigned32):
    """Custom type cItpXuaInstOffProcNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CItpXuaInstOffProcNumber_Type.__name__ = "Unsigned32"
_CItpXuaInstOffProcNumber_Object = MibTableColumn
cItpXuaInstOffProcNumber = _CItpXuaInstOffProcNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 2, 1, 1, 8),
    _CItpXuaInstOffProcNumber_Type()
)
cItpXuaInstOffProcNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaInstOffProcNumber.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstOffProcNumber.setDescription("When the XUA instance is offloaded to a SAMI (i.e. cItpXuaInstOffload is true and cItpXuaInstOffloadSlot points to SAMI line card), this object specifies the processor number on SAMI where XUA instance is offloaded. When the XUA instance is offloaded to a Flexwan, this object specifies the bay number where XUA instance is offloaded. Otherwise, when cItpXuaInstOffload is false, this object is not defined.")
_CItpXuaInstLocalIp_ObjectIdentity = ObjectIdentity
cItpXuaInstLocalIp = _CItpXuaInstLocalIp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 3)
)
_CItpXuaInstLocalIpTable_Object = MibTable
cItpXuaInstLocalIpTable = _CItpXuaInstLocalIpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cItpXuaInstLocalIpTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstLocalIpTable.setDescription("A table of Local IP addresses for the XUA instances. For a given instance, there can be multiple local IP addresses which are used for the multi-homing feature of the SCTP associations. This table lists out the configured local IP addresses. Entries are added to this table via cItpXuaInstLocalIpRowStatus in accordance with the RowStatus convention.")
_CItpXuaInstLocalIpTableEntry_Object = MibTableRow
cItpXuaInstLocalIpTableEntry = _CItpXuaInstLocalIpTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 3, 1, 1)
)
cItpXuaInstLocalIpTableEntry.setIndexNames(
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaInstPort"),
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaInstAddrNum"),
)
if mibBuilder.loadTexts:
    cItpXuaInstLocalIpTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstLocalIpTableEntry.setDescription("A list of attributes of the Local IP addresses for the XUA instances.")


class _CItpXuaInstAddrNum_Type(Unsigned32):
    """Custom type cItpXuaInstAddrNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CItpXuaInstAddrNum_Type.__name__ = "Unsigned32"
_CItpXuaInstAddrNum_Object = MibTableColumn
cItpXuaInstAddrNum = _CItpXuaInstAddrNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 3, 1, 1, 1),
    _CItpXuaInstAddrNum_Type()
)
cItpXuaInstAddrNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpXuaInstAddrNum.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstAddrNum.setDescription("This object specifies the index for one of local IP addresses for the XUA instance which is identified by cItpXuaInstPort.")
_CItpXuaInstLocalIpType_Type = InetAddressType
_CItpXuaInstLocalIpType_Object = MibTableColumn
cItpXuaInstLocalIpType = _CItpXuaInstLocalIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 3, 1, 1, 2),
    _CItpXuaInstLocalIpType_Type()
)
cItpXuaInstLocalIpType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaInstLocalIpType.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstLocalIpType.setDescription("This object contains the type of the local IP address used to create the association for ASPs connecting to the XUA instance specified by the cItpXuaInstPort.")
_CItpXuaInstLocalIpAddr_Type = InetAddress
_CItpXuaInstLocalIpAddr_Object = MibTableColumn
cItpXuaInstLocalIpAddr = _CItpXuaInstLocalIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 3, 1, 1, 3),
    _CItpXuaInstLocalIpAddr_Type()
)
cItpXuaInstLocalIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaInstLocalIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstLocalIpAddr.setDescription("This object contains the local IP address used to create the association for ASPs connecting to the XUA instance specified by the cItpXuaInstPort.")
_CItpXuaInstLocalIpRowStatus_Type = RowStatus
_CItpXuaInstLocalIpRowStatus_Object = MibTableColumn
cItpXuaInstLocalIpRowStatus = _CItpXuaInstLocalIpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 3, 1, 1, 4),
    _CItpXuaInstLocalIpRowStatus_Type()
)
cItpXuaInstLocalIpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaInstLocalIpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaInstLocalIpRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cItpXuaInstLocalIpTable following the RowStatus textual convention.")
_CItpXuaSgm_ObjectIdentity = ObjectIdentity
cItpXuaSgm = _CItpXuaSgm_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4)
)
_CItpXuaSgmTable_Object = MibTable
cItpXuaSgmTable = _CItpXuaSgmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cItpXuaSgmTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmTable.setDescription("A table of SG Mate attributes. Entries are added to this table via cItpXuaSgmRowStatus in accordance with the RowStatus convention.")
_CItpXuaSgmTableEntry_Object = MibTableRow
cItpXuaSgmTableEntry = _CItpXuaSgmTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1)
)
cItpXuaSgmTableEntry.setIndexNames(
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaSgmName"),
)
if mibBuilder.loadTexts:
    cItpXuaSgmTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmTableEntry.setDescription("A list of SG Mate attributes.")
_CItpXuaSgmName_Type = CItpTcXuaName
_CItpXuaSgmName_Object = MibTableColumn
cItpXuaSgmName = _CItpXuaSgmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 1),
    _CItpXuaSgmName_Type()
)
cItpXuaSgmName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpXuaSgmName.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmName.setDescription("The name of the SG Mate.")
_CItpXuaSgmAssocId_Type = Unsigned32
_CItpXuaSgmAssocId_Object = MibTableColumn
cItpXuaSgmAssocId = _CItpXuaSgmAssocId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 2),
    _CItpXuaSgmAssocId_Type()
)
cItpXuaSgmAssocId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaSgmAssocId.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmAssocId.setDescription("This is the association identifier defined in the Stream Control Transmission Protocol(SCTP) MIB. A value greater than zero indicates a valid association and zero indicates no association.")
_CItpXuaSgmLocalPort_Type = InetPortNumber
_CItpXuaSgmLocalPort_Object = MibTableColumn
cItpXuaSgmLocalPort = _CItpXuaSgmLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 3),
    _CItpXuaSgmLocalPort_Type()
)
cItpXuaSgmLocalPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaSgmLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmLocalPort.setDescription("This object contains the local SCTP port number used to create the association supporting this link. This local port determines the XUA instance that this SG Mate is connected with. The value zero is not allowed.")
_CItpXuaSgmRemotePort_Type = InetPortNumber
_CItpXuaSgmRemotePort_Object = MibTableColumn
cItpXuaSgmRemotePort = _CItpXuaSgmRemotePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 4),
    _CItpXuaSgmRemotePort_Type()
)
cItpXuaSgmRemotePort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaSgmRemotePort.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmRemotePort.setDescription("This object contains the remote SCTP port number used to create the association supporting this link. The value zero is not allowed.")


class _CItpXuaSgmShut_Type(TruthValue):
    """Custom type cItpXuaSgmShut based on TruthValue"""
    defaultValue = 2


_CItpXuaSgmShut_Type.__name__ = "TruthValue"
_CItpXuaSgmShut_Object = MibTableColumn
cItpXuaSgmShut = _CItpXuaSgmShut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 6),
    _CItpXuaSgmShut_Type()
)
cItpXuaSgmShut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaSgmShut.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmShut.setDescription("The SG Mate shut truth value. 'true' Indicates that the SG Mate has been shutdown by an administrative action. 'false' Indicates that the SG Mate is not shutdown.")
_CItpXuaSgmActiveTS_Type = TimeTicks
_CItpXuaSgmActiveTS_Object = MibTableColumn
cItpXuaSgmActiveTS = _CItpXuaSgmActiveTS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 7),
    _CItpXuaSgmActiveTS_Type()
)
cItpXuaSgmActiveTS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaSgmActiveTS.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmActiveTS.setDescription("The value of system timestamp at the time when this SG Mate became active. A value of zero (0) indicates that the SG Mate is not active.")


class _CItpXuaSgmQosClass_Type(CItpTcQos):
    """Custom type cItpXuaSgmQosClass based on CItpTcQos"""
    defaultValue = 0


_CItpXuaSgmQosClass_Type.__name__ = "CItpTcQos"
_CItpXuaSgmQosClass_Object = MibTableColumn
cItpXuaSgmQosClass = _CItpXuaSgmQosClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 8),
    _CItpXuaSgmQosClass_Type()
)
cItpXuaSgmQosClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaSgmQosClass.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmQosClass.setDescription("This object specifies the QOS class for the SG Mate. The value of 255 is not applicable. A value of zero (0) indicates that QOS class is not defined.")


class _CItpXuaSgmPassive_Type(TruthValue):
    """Custom type cItpXuaSgmPassive based on TruthValue"""
    defaultValue = 1


_CItpXuaSgmPassive_Type.__name__ = "TruthValue"
_CItpXuaSgmPassive_Object = MibTableColumn
cItpXuaSgmPassive = _CItpXuaSgmPassive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 10),
    _CItpXuaSgmPassive_Type()
)
cItpXuaSgmPassive.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaSgmPassive.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmPassive.setDescription("The SG Mate Passive truth value. 'true' Indicates that the SG Mate is passive, i.e. it waits for the SG Mate to initiate the SCTP association. 'false' Indicates that the SG Mate is not passive, i.e., it initiates the SCTP association with its SG Mate.")
_CItpXuaSgmState_Type = CItpXuaAspState
_CItpXuaSgmState_Object = MibTableColumn
cItpXuaSgmState = _CItpXuaSgmState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 11),
    _CItpXuaSgmState_Type()
)
cItpXuaSgmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaSgmState.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmState.setDescription("The state of the SG Mate. Only active and inactive states are applicable.")
_CItpXuaSgmRowStatus_Type = RowStatus
_CItpXuaSgmRowStatus_Object = MibTableColumn
cItpXuaSgmRowStatus = _CItpXuaSgmRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 12),
    _CItpXuaSgmRowStatus_Type()
)
cItpXuaSgmRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaSgmRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cItpXuaSgmTable following the RowStatus textual convention.")


class _CItpXuaSgmCongLevel_Type(Unsigned32):
    """Custom type cItpXuaSgmCongLevel based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CItpXuaSgmCongLevel_Type.__name__ = "Unsigned32"
_CItpXuaSgmCongLevel_Object = MibTableColumn
cItpXuaSgmCongLevel = _CItpXuaSgmCongLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 13),
    _CItpXuaSgmCongLevel_Type()
)
cItpXuaSgmCongLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaSgmCongLevel.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmCongLevel.setDescription("The current congestion level for the SG Mate. A zero value indicates that the SG Mate is not congested. The higher numbers indicate the higher levels of congestion. The congestion level is determined from the SCTP congestion indication and the SCON level received from the SG Mate.")
_CItpXuaSgmAssocState_Type = CItpXuaAssocState
_CItpXuaSgmAssocState_Object = MibTableColumn
cItpXuaSgmAssocState = _CItpXuaSgmAssocState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 14),
    _CItpXuaSgmAssocState_Type()
)
cItpXuaSgmAssocState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaSgmAssocState.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmAssocState.setDescription("The state of the SG Mate SCTP Association.")


class _CItpXuaSgmAssocFailedReason_Type(SnmpAdminString):
    """Custom type cItpXuaSgmAssocFailedReason based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 35),
    )


_CItpXuaSgmAssocFailedReason_Type.__name__ = "SnmpAdminString"
_CItpXuaSgmAssocFailedReason_Object = MibTableColumn
cItpXuaSgmAssocFailedReason = _CItpXuaSgmAssocFailedReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 4, 1, 1, 15),
    _CItpXuaSgmAssocFailedReason_Type()
)
cItpXuaSgmAssocFailedReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaSgmAssocFailedReason.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmAssocFailedReason.setDescription("The SG Mate SCTP Association failure reason.")
_CItpXuaAsp_ObjectIdentity = ObjectIdentity
cItpXuaAsp = _CItpXuaAsp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5)
)
_CItpXuaAspTable_Object = MibTable
cItpXuaAspTable = _CItpXuaAspTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cItpXuaAspTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspTable.setDescription("A table of Application Server Processes (ASP). Entries are added to this table via cItpXuaAspRowStatus in accordance with the RowStatus convention.")
_CItpXuaAspTableEntry_Object = MibTableRow
cItpXuaAspTableEntry = _CItpXuaAspTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1)
)
cItpXuaAspTableEntry.setIndexNames(
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaAspName"),
)
if mibBuilder.loadTexts:
    cItpXuaAspTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspTableEntry.setDescription("A list of Application Server Processes.")
_CItpXuaAspName_Type = CItpTcXuaName
_CItpXuaAspName_Object = MibTableColumn
cItpXuaAspName = _CItpXuaAspName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 1),
    _CItpXuaAspName_Type()
)
cItpXuaAspName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpXuaAspName.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspName.setDescription("The name of the Applicaton Server Process.")


class _CItpXuaAspAssocId_Type(Unsigned32):
    """Custom type cItpXuaAspAssocId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CItpXuaAspAssocId_Type.__name__ = "Unsigned32"
_CItpXuaAspAssocId_Object = MibTableColumn
cItpXuaAspAssocId = _CItpXuaAspAssocId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 2),
    _CItpXuaAspAssocId_Type()
)
cItpXuaAspAssocId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspAssocId.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpXuaAspAssocId.setDescription("Association Identifiers can be greater than 65,535. This object has been replaced by cItpXuaAspAssocIdU32.")
_CItpXuaAspLocalPort_Type = InetPortNumber
_CItpXuaAspLocalPort_Object = MibTableColumn
cItpXuaAspLocalPort = _CItpXuaAspLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 3),
    _CItpXuaAspLocalPort_Type()
)
cItpXuaAspLocalPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAspLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspLocalPort.setDescription("This object contains the local SCTP port number used to create the association supporting this link. This local port determines the XUA instance that this ASP is connected with. The value zero is not allowed.")
_CItpXuaAspRemotePort_Type = InetPortNumber
_CItpXuaAspRemotePort_Object = MibTableColumn
cItpXuaAspRemotePort = _CItpXuaAspRemotePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 4),
    _CItpXuaAspRemotePort_Type()
)
cItpXuaAspRemotePort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAspRemotePort.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspRemotePort.setDescription("This object contains the configured remote SCTP port number used to create the association supporting this link. The value zero means any non-zero remote port is acceptable. The actual remote port can be determined from SCTP association in cItpXuaAspAssocIdU32.")
_CItpXuaAspProtocol_Type = CItpXuaProtocol
_CItpXuaAspProtocol_Object = MibTableColumn
cItpXuaAspProtocol = _CItpXuaAspProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 5),
    _CItpXuaAspProtocol_Type()
)
cItpXuaAspProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAspProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspProtocol.setDescription("The protocol used by this ASP. Only M3UA or SUA are allowed.")


class _CItpXuaAspShut_Type(TruthValue):
    """Custom type cItpXuaAspShut based on TruthValue"""
    defaultValue = 2


_CItpXuaAspShut_Type.__name__ = "TruthValue"
_CItpXuaAspShut_Object = MibTableColumn
cItpXuaAspShut = _CItpXuaAspShut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 6),
    _CItpXuaAspShut_Type()
)
cItpXuaAspShut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAspShut.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspShut.setDescription("The ASP Shut truth value. 'true' Indicates that the ASP has been shutdown by an administrative action. 'false' Indicates that the ASP is not shutdown.")


class _CItpXuaAspBlocked_Type(TruthValue):
    """Custom type cItpXuaAspBlocked based on TruthValue"""
    defaultValue = 2


_CItpXuaAspBlocked_Type.__name__ = "TruthValue"
_CItpXuaAspBlocked_Object = MibTableColumn
cItpXuaAspBlocked = _CItpXuaAspBlocked_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 7),
    _CItpXuaAspBlocked_Type()
)
cItpXuaAspBlocked.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAspBlocked.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspBlocked.setDescription("When an ASP is blocked, it cannot receive normal data traffic, but it can send or receive control messages. The ASP Blocked truth value. 'true' Indicates that the ASP has been blocked by an administrative action. 'false' Indicates that the ASP is not blocked.")


class _CItpXuaAspQosClass_Type(CItpTcQos):
    """Custom type cItpXuaAspQosClass based on CItpTcQos"""
    defaultValue = 0


_CItpXuaAspQosClass_Type.__name__ = "CItpTcQos"
_CItpXuaAspQosClass_Object = MibTableColumn
cItpXuaAspQosClass = _CItpXuaAspQosClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 9),
    _CItpXuaAspQosClass_Type()
)
cItpXuaAspQosClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAspQosClass.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspQosClass.setDescription("This object specifies the QOS class for the ASP. The value of 255 is not applicable. A value of zero (0) indicates that QOS class is not defined. When QOS class is defined, it overrides the QOS class specified by cItpXuaAsQosClass.")


class _CItpXuaAspIdentifier_Type(Unsigned32):
    """Custom type cItpXuaAspIdentifier based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CItpXuaAspIdentifier_Type.__name__ = "Unsigned32"
_CItpXuaAspIdentifier_Object = MibTableColumn
cItpXuaAspIdentifier = _CItpXuaAspIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 10),
    _CItpXuaAspIdentifier_Type()
)
cItpXuaAspIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspIdentifier.setReference("3.5.1 ASP Up in M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspIdentifier.setDescription("A unique value received by the Signaling Gateway from the ASP as part of ASP UP message.")
_CItpXuaAspRowStatus_Type = RowStatus
_CItpXuaAspRowStatus_Object = MibTableColumn
cItpXuaAspRowStatus = _CItpXuaAspRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 11),
    _CItpXuaAspRowStatus_Type()
)
cItpXuaAspRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAspRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cItpXuaAspTable following the RowStatus textual convention.")


class _CItpXuaAspCongLevel_Type(Unsigned32):
    """Custom type cItpXuaAspCongLevel based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CItpXuaAspCongLevel_Type.__name__ = "Unsigned32"
_CItpXuaAspCongLevel_Object = MibTableColumn
cItpXuaAspCongLevel = _CItpXuaAspCongLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 12),
    _CItpXuaAspCongLevel_Type()
)
cItpXuaAspCongLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspCongLevel.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspCongLevel.setReference("3.4.4 Signalling Congestion (SCON) in M3UA RFC 3332 and 3.10.24 Congestion Level SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspCongLevel.setDescription("The current congestion level for this ASP. A zero value indicates that the ASP is not congested. The higher numbers indicate the higher levels of congestion. The congestion level is determined from the SCTP congestion indication and the SCON level received from the ASP.")
_CItpXuaAspAssocIdU32_Type = Unsigned32
_CItpXuaAspAssocIdU32_Object = MibTableColumn
cItpXuaAspAssocIdU32 = _CItpXuaAspAssocIdU32_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 13),
    _CItpXuaAspAssocIdU32_Type()
)
cItpXuaAspAssocIdU32.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspAssocIdU32.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspAssocIdU32.setDescription("This is the association identifier defined in the Stream Control Transmission Protocol(SCTP) MIB. A value greater than zero indicates a valid association and zero indicates no association.")
_CItpXuaAspAssocState_Type = CItpXuaAssocState
_CItpXuaAspAssocState_Object = MibTableColumn
cItpXuaAspAssocState = _CItpXuaAspAssocState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 14),
    _CItpXuaAspAssocState_Type()
)
cItpXuaAspAssocState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspAssocState.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspAssocState.setDescription("The state of the ASP SCTP Association.")


class _CItpXuaAspAssocFailedReason_Type(SnmpAdminString):
    """Custom type cItpXuaAspAssocFailedReason based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 35),
    )


_CItpXuaAspAssocFailedReason_Type.__name__ = "SnmpAdminString"
_CItpXuaAspAssocFailedReason_Object = MibTableColumn
cItpXuaAspAssocFailedReason = _CItpXuaAspAssocFailedReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 5, 1, 1, 15),
    _CItpXuaAspAssocFailedReason_Type()
)
cItpXuaAspAssocFailedReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspAssocFailedReason.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspAssocFailedReason.setDescription("The ASP SCTP Association failure reason.")
_CItpXuaAspRemoteIp_ObjectIdentity = ObjectIdentity
cItpXuaAspRemoteIp = _CItpXuaAspRemoteIp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 6)
)
_CItpXuaAspRemoteIpTable_Object = MibTable
cItpXuaAspRemoteIpTable = _CItpXuaAspRemoteIpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cItpXuaAspRemoteIpTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspRemoteIpTable.setDescription("A table of Remote IP addresses for the Application Server Processes (ASP). For a given ASP, there can be multiple remote IP addresses which are used for the multi-homing feature of the SCTP associations. Entries are added to this table via cItpXuaAspRemoteIpRowStatus in accordance with the RowStatus convention.")
_CItpXuaAspRemoteIpTableEntry_Object = MibTableRow
cItpXuaAspRemoteIpTableEntry = _CItpXuaAspRemoteIpTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 6, 1, 1)
)
cItpXuaAspRemoteIpTableEntry.setIndexNames(
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaAspName"),
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaAspAddrNum"),
)
if mibBuilder.loadTexts:
    cItpXuaAspRemoteIpTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspRemoteIpTableEntry.setDescription("A list of Remote IP addresses for the Application Server Processes.")


class _CItpXuaAspAddrNum_Type(Unsigned32):
    """Custom type cItpXuaAspAddrNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CItpXuaAspAddrNum_Type.__name__ = "Unsigned32"
_CItpXuaAspAddrNum_Object = MibTableColumn
cItpXuaAspAddrNum = _CItpXuaAspAddrNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 6, 1, 1, 1),
    _CItpXuaAspAddrNum_Type()
)
cItpXuaAspAddrNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpXuaAspAddrNum.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspAddrNum.setDescription("This object specifies the index for the ASP's remote IP address. The ASP Name in cItpXuaAspName specifies the ASP.")
_CItpXuaAspRemoteIpType_Type = InetAddressType
_CItpXuaAspRemoteIpType_Object = MibTableColumn
cItpXuaAspRemoteIpType = _CItpXuaAspRemoteIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 6, 1, 1, 2),
    _CItpXuaAspRemoteIpType_Type()
)
cItpXuaAspRemoteIpType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAspRemoteIpType.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspRemoteIpType.setDescription("This object contains the type of the remote IP address used to create the association supporting this ASP.")
_CItpXuaAspRemoteIpAddr_Type = InetAddress
_CItpXuaAspRemoteIpAddr_Object = MibTableColumn
cItpXuaAspRemoteIpAddr = _CItpXuaAspRemoteIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 6, 1, 1, 3),
    _CItpXuaAspRemoteIpAddr_Type()
)
cItpXuaAspRemoteIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAspRemoteIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspRemoteIpAddr.setDescription("This object contains the remote IP address used to create the association supporting this ASP.")
_CItpXuaAspRemoteIpRowStatus_Type = RowStatus
_CItpXuaAspRemoteIpRowStatus_Object = MibTableColumn
cItpXuaAspRemoteIpRowStatus = _CItpXuaAspRemoteIpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 6, 1, 1, 4),
    _CItpXuaAspRemoteIpRowStatus_Type()
)
cItpXuaAspRemoteIpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAspRemoteIpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspRemoteIpRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cItpXuaAspRemoteIpTable following the RowStatus textual convention.")
_CItpXuaAspRemoteIpDestState_Type = CItpXuaRemoteIpDestState
_CItpXuaAspRemoteIpDestState_Object = MibTableColumn
cItpXuaAspRemoteIpDestState = _CItpXuaAspRemoteIpDestState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 6, 1, 1, 5),
    _CItpXuaAspRemoteIpDestState_Type()
)
cItpXuaAspRemoteIpDestState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspRemoteIpDestState.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspRemoteIpDestState.setDescription("This object contains the remote IP state used to create the association supporting this ASP.")
_CItpXuaAspStats_ObjectIdentity = ObjectIdentity
cItpXuaAspStats = _CItpXuaAspStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7)
)
_CItpXuaAspStatsTable_Object = MibTable
cItpXuaAspStatsTable = _CItpXuaAspStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cItpXuaAspStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspStatsTable.setDescription("A table of Application Server Processes (ASP) statistics.")
_CItpXuaAspStatsTableEntry_Object = MibTableRow
cItpXuaAspStatsTableEntry = _CItpXuaAspStatsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1)
)
cItpXuaAspStatsTableEntry.setIndexNames(
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaAspName"),
)
if mibBuilder.loadTexts:
    cItpXuaAspStatsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspStatsTableEntry.setDescription("A list of ASP statistics.")
_CItpXuaAspPktsFromAsp_Type = Counter32
_CItpXuaAspPktsFromAsp_Object = MibTableColumn
cItpXuaAspPktsFromAsp = _CItpXuaAspPktsFromAsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 1),
    _CItpXuaAspPktsFromAsp_Type()
)
cItpXuaAspPktsFromAsp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspPktsFromAsp.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspPktsFromAsp.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpXuaAspPktsFromAsp.setDescription("The number of MSUs received from this ASP.")
_CItpXuaAspPktsToAsp_Type = Counter32
_CItpXuaAspPktsToAsp_Object = MibTableColumn
cItpXuaAspPktsToAsp = _CItpXuaAspPktsToAsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 2),
    _CItpXuaAspPktsToAsp_Type()
)
cItpXuaAspPktsToAsp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspPktsToAsp.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspPktsToAsp.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpXuaAspPktsToAsp.setDescription("The number of MSUs sent to this ASP.")
_CItpXuaAspPktsFromMtp3_Type = Counter32
_CItpXuaAspPktsFromMtp3_Object = MibTableColumn
cItpXuaAspPktsFromMtp3 = _CItpXuaAspPktsFromMtp3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 3),
    _CItpXuaAspPktsFromMtp3_Type()
)
cItpXuaAspPktsFromMtp3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspPktsFromMtp3.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspPktsFromMtp3.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpXuaAspPktsFromMtp3.setDescription("The number of MSUs received from MTP3.")
_CItpXuaAspPktsToMtp3_Type = Counter32
_CItpXuaAspPktsToMtp3_Object = MibTableColumn
cItpXuaAspPktsToMtp3 = _CItpXuaAspPktsToMtp3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 4),
    _CItpXuaAspPktsToMtp3_Type()
)
cItpXuaAspPktsToMtp3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspPktsToMtp3.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspPktsToMtp3.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpXuaAspPktsToMtp3.setDescription("The number of MSUs sent to MTP3.")
_CItpXuaAspASPUPsRcvd_Type = Counter32
_CItpXuaAspASPUPsRcvd_Object = MibTableColumn
cItpXuaAspASPUPsRcvd = _CItpXuaAspASPUPsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 5),
    _CItpXuaAspASPUPsRcvd_Type()
)
cItpXuaAspASPUPsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspASPUPsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspASPUPsRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspASPUPsRcvd.setReference("Section 3.5.1 ASP Up (UP) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspASPUPsRcvd.setDescription("The number of ASP Up messages received.")
_CItpXuaAspASPUPACKsSent_Type = Counter32
_CItpXuaAspASPUPACKsSent_Object = MibTableColumn
cItpXuaAspASPUPACKsSent = _CItpXuaAspASPUPACKsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 6),
    _CItpXuaAspASPUPACKsSent_Type()
)
cItpXuaAspASPUPACKsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspASPUPACKsSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspASPUPACKsSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspASPUPACKsSent.setReference("Section 3.5.2 ASP Up Acknowledgement (ASP Up Ack) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspASPUPACKsSent.setDescription("The number of ASP Up ACK messages sent.")
_CItpXuaAspASPDNsRcvd_Type = Counter32
_CItpXuaAspASPDNsRcvd_Object = MibTableColumn
cItpXuaAspASPDNsRcvd = _CItpXuaAspASPDNsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 7),
    _CItpXuaAspASPDNsRcvd_Type()
)
cItpXuaAspASPDNsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspASPDNsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspASPDNsRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspASPDNsRcvd.setReference("Section 3.5.3 ASP Down of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspASPDNsRcvd.setDescription("The number of ASP Down messages received.")
_CItpXuaAspASPDNACKsSent_Type = Counter32
_CItpXuaAspASPDNACKsSent_Object = MibTableColumn
cItpXuaAspASPDNACKsSent = _CItpXuaAspASPDNACKsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 8),
    _CItpXuaAspASPDNACKsSent_Type()
)
cItpXuaAspASPDNACKsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspASPDNACKsSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspASPDNACKsSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspASPDNACKsSent.setReference("Section 3.5.4 ASP Down Acknowledgement (ASP Down Ack) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspASPDNACKsSent.setDescription("The number of ASP Down ACK messages sent.")
_CItpXuaAspASPACsRcvd_Type = Counter32
_CItpXuaAspASPACsRcvd_Object = MibTableColumn
cItpXuaAspASPACsRcvd = _CItpXuaAspASPACsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 9),
    _CItpXuaAspASPACsRcvd_Type()
)
cItpXuaAspASPACsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspASPACsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspASPACsRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspASPACsRcvd.setReference("Sections 3.7.1 ASP Active of M3UA draft and 3.6.1 of SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspASPACsRcvd.setDescription("The number of ASP Active messages received.")
_CItpXuaAspASPACACKsSent_Type = Counter32
_CItpXuaAspASPACACKsSent_Object = MibTableColumn
cItpXuaAspASPACACKsSent = _CItpXuaAspASPACACKsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 10),
    _CItpXuaAspASPACACKsSent_Type()
)
cItpXuaAspASPACACKsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspASPACACKsSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspASPACACKsSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspASPACACKsSent.setReference("Sections 3.7.2 ASP Active Acknowledgement (ASP Active Ack) of M3UA draft and 3.6.2 ASP Active (ACTIVE) of SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspASPACACKsSent.setDescription("The number of ASP Active ACK messages sent.")
_CItpXuaAspASPIAsRcvd_Type = Counter32
_CItpXuaAspASPIAsRcvd_Object = MibTableColumn
cItpXuaAspASPIAsRcvd = _CItpXuaAspASPIAsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 11),
    _CItpXuaAspASPIAsRcvd_Type()
)
cItpXuaAspASPIAsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspASPIAsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspASPIAsRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspASPIAsRcvd.setReference("Sections 3.7.3 ASP Inactive of M3UA draft and 3.6.3 of SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspASPIAsRcvd.setDescription("The number of ASP Inactive messages received.")
_CItpXuaAspASPIAACKsSent_Type = Counter32
_CItpXuaAspASPIAACKsSent_Object = MibTableColumn
cItpXuaAspASPIAACKsSent = _CItpXuaAspASPIAACKsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 12),
    _CItpXuaAspASPIAACKsSent_Type()
)
cItpXuaAspASPIAACKsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspASPIAACKsSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspASPIAACKsSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspASPIAACKsSent.setReference("Sections 3.7.4 ASP Inactive Acknowledgement (ASP Inactive Ack) of M3UA draft and 3.6.4 ASP Inactive (INACTIVE) of SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspASPIAACKsSent.setDescription("The number of ASP Inactive ACK messages sent.")
_CItpXuaAspErrorsRcvd_Type = Counter32
_CItpXuaAspErrorsRcvd_Object = MibTableColumn
cItpXuaAspErrorsRcvd = _CItpXuaAspErrorsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 13),
    _CItpXuaAspErrorsRcvd_Type()
)
cItpXuaAspErrorsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspErrorsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspErrorsRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspErrorsRcvd.setReference("Sections 3.8.1 Error of M3UA draft and 3.7.1 Error (ERR) of SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspErrorsRcvd.setDescription("The number of ASP Error messages received.")
_CItpXuaAspErrorsSent_Type = Counter32
_CItpXuaAspErrorsSent_Object = MibTableColumn
cItpXuaAspErrorsSent = _CItpXuaAspErrorsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 14),
    _CItpXuaAspErrorsSent_Type()
)
cItpXuaAspErrorsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspErrorsSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspErrorsSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspErrorsSent.setReference("Sections 3.8.1 Error of M3UA draft and 3.7.1 Error (ERR) of SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspErrorsSent.setDescription("The number of ASP Error messages sent.")
_CItpXuaAspNotifysSent_Type = Counter32
_CItpXuaAspNotifysSent_Object = MibTableColumn
cItpXuaAspNotifysSent = _CItpXuaAspNotifysSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 15),
    _CItpXuaAspNotifysSent_Type()
)
cItpXuaAspNotifysSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspNotifysSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspNotifysSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspNotifysSent.setReference("Sections 3.8.2 Notify of M3UA draft and 3.7.2 Notify (NTFY) of SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspNotifysSent.setDescription("The number of ASP Notify messages sent.")
_CItpXuaAspDUNAsRcvd_Type = Counter32
_CItpXuaAspDUNAsRcvd_Object = MibTableColumn
cItpXuaAspDUNAsRcvd = _CItpXuaAspDUNAsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 16),
    _CItpXuaAspDUNAsRcvd_Type()
)
cItpXuaAspDUNAsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspDUNAsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspDUNAsRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspDUNAsRcvd.setReference("Section 3.4.1 Destination Unavailable (DUNA) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspDUNAsRcvd.setDescription("The number of Destination Unavailable messages received.")
_CItpXuaAspDUNAsSent_Type = Counter32
_CItpXuaAspDUNAsSent_Object = MibTableColumn
cItpXuaAspDUNAsSent = _CItpXuaAspDUNAsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 17),
    _CItpXuaAspDUNAsSent_Type()
)
cItpXuaAspDUNAsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspDUNAsSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspDUNAsSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspDUNAsSent.setReference("Section 3.4.1 Destination Unavailable (DUNA) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspDUNAsSent.setDescription("The number of Destination Unavailable messages sent.")
_CItpXuaAspDAVAsRcvd_Type = Counter32
_CItpXuaAspDAVAsRcvd_Object = MibTableColumn
cItpXuaAspDAVAsRcvd = _CItpXuaAspDAVAsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 18),
    _CItpXuaAspDAVAsRcvd_Type()
)
cItpXuaAspDAVAsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspDAVAsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspDAVAsRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspDAVAsRcvd.setReference("Section 3.4.2 Destination Available (DAVA) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspDAVAsRcvd.setDescription("The number of Destination Available messages received.")
_CItpXuaAspDAVAsSent_Type = Counter32
_CItpXuaAspDAVAsSent_Object = MibTableColumn
cItpXuaAspDAVAsSent = _CItpXuaAspDAVAsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 19),
    _CItpXuaAspDAVAsSent_Type()
)
cItpXuaAspDAVAsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspDAVAsSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspDAVAsSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspDAVAsSent.setReference("Section 3.4.2 Destination Available (DAVA) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspDAVAsSent.setDescription("The number of Destination Available messages sent.")
_CItpXuaAspDUPUsRcvd_Type = Counter32
_CItpXuaAspDUPUsRcvd_Object = MibTableColumn
cItpXuaAspDUPUsRcvd = _CItpXuaAspDUPUsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 20),
    _CItpXuaAspDUPUsRcvd_Type()
)
cItpXuaAspDUPUsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspDUPUsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspDUPUsRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspDUPUsRcvd.setReference("Section 3.4.5 Destination User Part Unavailable (DUPU) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspDUPUsRcvd.setDescription("The number of Destination User Part Unavailable messages received.")
_CItpXuaAspDUPUsSent_Type = Counter32
_CItpXuaAspDUPUsSent_Object = MibTableColumn
cItpXuaAspDUPUsSent = _CItpXuaAspDUPUsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 21),
    _CItpXuaAspDUPUsSent_Type()
)
cItpXuaAspDUPUsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspDUPUsSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspDUPUsSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspDUPUsSent.setReference("Section 3.4.5 Destination User Part Unavailable (DUPU) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspDUPUsSent.setDescription("The number of Destination User Part Unavailable messages sent.")
_CItpXuaAspDAUDsRcvd_Type = Counter32
_CItpXuaAspDAUDsRcvd_Object = MibTableColumn
cItpXuaAspDAUDsRcvd = _CItpXuaAspDAUDsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 22),
    _CItpXuaAspDAUDsRcvd_Type()
)
cItpXuaAspDAUDsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspDAUDsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspDAUDsRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspDAUDsRcvd.setReference("Section 3.4.3 Destination State Audit (DAUD) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspDAUDsRcvd.setDescription("The number of Destination State Audit messages received.")
_CItpXuaAspDAUDsSent_Type = Counter32
_CItpXuaAspDAUDsSent_Object = MibTableColumn
cItpXuaAspDAUDsSent = _CItpXuaAspDAUDsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 23),
    _CItpXuaAspDAUDsSent_Type()
)
cItpXuaAspDAUDsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspDAUDsSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspDAUDsSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspDAUDsSent.setReference("Section 3.4.3 Destination State Audit (DAUD) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspDAUDsSent.setDescription("The number of Destination State Audit messages sent.")
_CItpXuaAspSCON0sRcvd_Type = Counter32
_CItpXuaAspSCON0sRcvd_Object = MibTableColumn
cItpXuaAspSCON0sRcvd = _CItpXuaAspSCON0sRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 24),
    _CItpXuaAspSCON0sRcvd_Type()
)
cItpXuaAspSCON0sRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspSCON0sRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspSCON0sRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspSCON0sRcvd.setReference("Section 3.4.4 Signalling Congestion (SCON) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspSCON0sRcvd.setDescription("The number of Signaling Congestion messages with congestion level 0 (or no congestion) received.")
_CItpXuaAspSCON1sRcvd_Type = Counter32
_CItpXuaAspSCON1sRcvd_Object = MibTableColumn
cItpXuaAspSCON1sRcvd = _CItpXuaAspSCON1sRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 25),
    _CItpXuaAspSCON1sRcvd_Type()
)
cItpXuaAspSCON1sRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspSCON1sRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspSCON1sRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspSCON1sRcvd.setReference("Section 3.4.4 Signalling Congestion (SCON) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspSCON1sRcvd.setDescription("The number of Signaling Congestion messages with congestion level 1 received.")
_CItpXuaAspSCON2sRcvd_Type = Counter32
_CItpXuaAspSCON2sRcvd_Object = MibTableColumn
cItpXuaAspSCON2sRcvd = _CItpXuaAspSCON2sRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 26),
    _CItpXuaAspSCON2sRcvd_Type()
)
cItpXuaAspSCON2sRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspSCON2sRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspSCON2sRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspSCON2sRcvd.setReference("Section 3.4.4 Signalling Congestion (SCON) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspSCON2sRcvd.setDescription("The number of Signaling Congestion messages with congestion level 2 received.")
_CItpXuaAspSCON3sRcvd_Type = Counter32
_CItpXuaAspSCON3sRcvd_Object = MibTableColumn
cItpXuaAspSCON3sRcvd = _CItpXuaAspSCON3sRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 27),
    _CItpXuaAspSCON3sRcvd_Type()
)
cItpXuaAspSCON3sRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspSCON3sRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspSCON3sRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspSCON3sRcvd.setReference("Section 3.4.4 Signalling Congestion (SCON) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspSCON3sRcvd.setDescription("The number of Signaling Congestion messages with congestion level 3 received.")
_CItpXuaAspSCON0sSent_Type = Counter32
_CItpXuaAspSCON0sSent_Object = MibTableColumn
cItpXuaAspSCON0sSent = _CItpXuaAspSCON0sSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 28),
    _CItpXuaAspSCON0sSent_Type()
)
cItpXuaAspSCON0sSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspSCON0sSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspSCON0sSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspSCON0sSent.setReference("Section 3.4.4 Signalling Congestion (SCON) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspSCON0sSent.setDescription("The number of Signaling Congestion messages with congestion level 0 (or no congestion) sent.")
_CItpXuaAspSCON1sSent_Type = Counter32
_CItpXuaAspSCON1sSent_Object = MibTableColumn
cItpXuaAspSCON1sSent = _CItpXuaAspSCON1sSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 29),
    _CItpXuaAspSCON1sSent_Type()
)
cItpXuaAspSCON1sSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspSCON1sSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspSCON1sSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspSCON1sSent.setReference("Section 3.4.4 Signalling Congestion (SCON) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspSCON1sSent.setDescription("The number of Signaling Congestion messages with congestion level 1 sent.")
_CItpXuaAspSCON2sSent_Type = Counter32
_CItpXuaAspSCON2sSent_Object = MibTableColumn
cItpXuaAspSCON2sSent = _CItpXuaAspSCON2sSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 30),
    _CItpXuaAspSCON2sSent_Type()
)
cItpXuaAspSCON2sSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspSCON2sSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspSCON2sSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspSCON2sSent.setReference("Section 3.4.4 Signalling Congestion (SCON) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspSCON2sSent.setDescription("The number of Signaling Congestion messages with congestion level 2 sent.")
_CItpXuaAspSCON3sSent_Type = Counter32
_CItpXuaAspSCON3sSent_Object = MibTableColumn
cItpXuaAspSCON3sSent = _CItpXuaAspSCON3sSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 31),
    _CItpXuaAspSCON3sSent_Type()
)
cItpXuaAspSCON3sSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspSCON3sSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspSCON3sSent.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAspSCON3sSent.setReference("Section 3.4.4 Signalling Congestion (SCON) of M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspSCON3sSent.setDescription("The number of Signaling Congestion messages with congestion level 3 sent.")
_CItpXuaAspBytesFromAsp_Type = Counter64
_CItpXuaAspBytesFromAsp_Object = MibTableColumn
cItpXuaAspBytesFromAsp = _CItpXuaAspBytesFromAsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 32),
    _CItpXuaAspBytesFromAsp_Type()
)
cItpXuaAspBytesFromAsp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspBytesFromAsp.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspBytesFromAsp.setUnits("Octets")
if mibBuilder.loadTexts:
    cItpXuaAspBytesFromAsp.setDescription("The number of octets received from this ASP.")
_CItpXuaAspBytesToAsp_Type = Counter64
_CItpXuaAspBytesToAsp_Object = MibTableColumn
cItpXuaAspBytesToAsp = _CItpXuaAspBytesToAsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 33),
    _CItpXuaAspBytesToAsp_Type()
)
cItpXuaAspBytesToAsp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspBytesToAsp.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspBytesToAsp.setUnits("Octets")
if mibBuilder.loadTexts:
    cItpXuaAspBytesToAsp.setDescription("The number of octets sent to this ASP.")
_CItpXuaAspBytesFromMtp3_Type = Counter64
_CItpXuaAspBytesFromMtp3_Object = MibTableColumn
cItpXuaAspBytesFromMtp3 = _CItpXuaAspBytesFromMtp3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 34),
    _CItpXuaAspBytesFromMtp3_Type()
)
cItpXuaAspBytesFromMtp3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspBytesFromMtp3.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspBytesFromMtp3.setUnits("Octets")
if mibBuilder.loadTexts:
    cItpXuaAspBytesFromMtp3.setDescription("The number of octets received from MTP3.")
_CItpXuaAspBytesToMtp3_Type = Counter64
_CItpXuaAspBytesToMtp3_Object = MibTableColumn
cItpXuaAspBytesToMtp3 = _CItpXuaAspBytesToMtp3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 7, 1, 1, 35),
    _CItpXuaAspBytesToMtp3_Type()
)
cItpXuaAspBytesToMtp3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspBytesToMtp3.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspBytesToMtp3.setUnits("Octets")
if mibBuilder.loadTexts:
    cItpXuaAspBytesToMtp3.setDescription("The number of octets sent to MTP3.")
_CItpXuaAs_ObjectIdentity = ObjectIdentity
cItpXuaAs = _CItpXuaAs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8)
)
_CItpXuaAsTable_Object = MibTable
cItpXuaAsTable = _CItpXuaAsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cItpXuaAsTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsTable.setDescription("A table of M3UA/SUA Application Server (AS) entries. Entries are added to this table via cItpXuaAsRowStatus in accordance with the RowStatus convention.")
_CItpXuaAsTableEntry_Object = MibTableRow
cItpXuaAsTableEntry = _CItpXuaAsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1)
)
cItpXuaAsTableEntry.setIndexNames(
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaAsName"),
)
if mibBuilder.loadTexts:
    cItpXuaAsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsTableEntry.setDescription("A list of M3UA/SUA AS attributes.")
_CItpXuaAsName_Type = CItpTcXuaName
_CItpXuaAsName_Object = MibTableColumn
cItpXuaAsName = _CItpXuaAsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 1),
    _CItpXuaAsName_Type()
)
cItpXuaAsName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpXuaAsName.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsName.setDescription("The Application Server name. This name has only local significance.")
_CItpXuaAsProtocol_Type = CItpXuaProtocol
_CItpXuaAsProtocol_Object = MibTableColumn
cItpXuaAsProtocol = _CItpXuaAsProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 2),
    _CItpXuaAsProtocol_Type()
)
cItpXuaAsProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsProtocol.setDescription("The protocol used by this AS.")


class _CItpXuaAsShut_Type(TruthValue):
    """Custom type cItpXuaAsShut based on TruthValue"""
    defaultValue = 2


_CItpXuaAsShut_Type.__name__ = "TruthValue"
_CItpXuaAsShut_Object = MibTableColumn
cItpXuaAsShut = _CItpXuaAsShut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 3),
    _CItpXuaAsShut_Type()
)
cItpXuaAsShut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsShut.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsShut.setDescription("The AS Shut truth value. 'true' Indicates that the AS has been shutdown by an administrative action. 'false' Indicates that the AS is not shutdown.")
_CItpXuaAsState_Type = CItpXuaAsState
_CItpXuaAsState_Object = MibTableColumn
cItpXuaAsState = _CItpXuaAsState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 4),
    _CItpXuaAsState_Type()
)
cItpXuaAsState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsState.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsState.setReference("4.3.2 AS States in M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAsState.setDescription("The Application Server (AS) state.")
_CItpXuaAsStateOnSgMate_Type = CItpXuaAsState
_CItpXuaAsStateOnSgMate_Object = MibTableColumn
cItpXuaAsStateOnSgMate = _CItpXuaAsStateOnSgMate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 5),
    _CItpXuaAsStateOnSgMate_Type()
)
cItpXuaAsStateOnSgMate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsStateOnSgMate.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsStateOnSgMate.setReference("4.3.2 AS States in M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAsStateOnSgMate.setDescription("The Application Server (AS) state on the mated Signaling Gateway. This object provides the status of an Application Service as provided by the Signaling Gateway Mated Protocol. This object can be used by the NMS to assist in problem determination. Each Signaling Gateway Mated pair should have same definitions. This allows the NMS examine the status Application Service from perspective of each Signalling Gateway. If the definitions are different on the mated pairs the NMS will be unable to determine the relationships between the ASes and mated pairs.")
_CItpXuaAsActiveTS_Type = TimeTicks
_CItpXuaAsActiveTS_Object = MibTableColumn
cItpXuaAsActiveTS = _CItpXuaAsActiveTS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 6),
    _CItpXuaAsActiveTS_Type()
)
cItpXuaAsActiveTS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsActiveTS.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsActiveTS.setDescription("The value of system uptime at the time when this AS became active. A value of zero (0) indicates that the AS is not active.")


class _CItpXuaAsQosClass_Type(CItpTcQos):
    """Custom type cItpXuaAsQosClass based on CItpTcQos"""
    defaultValue = 0


_CItpXuaAsQosClass_Type.__name__ = "CItpTcQos"
_CItpXuaAsQosClass_Object = MibTableColumn
cItpXuaAsQosClass = _CItpXuaAsQosClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 7),
    _CItpXuaAsQosClass_Type()
)
cItpXuaAsQosClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsQosClass.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsQosClass.setDescription("The AS specifies the QOS class for all its ASPs. The value of 255 is not applicable. A value of zero (0) indicates that QOS class is not defined. This value can be overridden by cItpXuaAspQosClass.")
_CItpXuaAsTrafMode_Type = CItpXuaTrafMode
_CItpXuaAsTrafMode_Object = MibTableColumn
cItpXuaAsTrafMode = _CItpXuaAsTrafMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 8),
    _CItpXuaAsTrafMode_Type()
)
cItpXuaAsTrafMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsTrafMode.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsTrafMode.setDescription("The traffic mode for the MSUs received for this AS.")
_CItpXuaAsRerouting_Type = TruthValue
_CItpXuaAsRerouting_Object = MibTableColumn
cItpXuaAsRerouting = _CItpXuaAsRerouting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 9),
    _CItpXuaAsRerouting_Type()
)
cItpXuaAsRerouting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsRerouting.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsRerouting.setDescription("The AS Rerouting truth value. 'true' Indicates that this SG is rerouting the traffic to the mated SG. 'false' Indicates that this SG is not rerouting the traffic to the mated SG.")


class _CItpXuaAsRoutingContext_Type(Unsigned32):
    """Custom type cItpXuaAsRoutingContext based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CItpXuaAsRoutingContext_Type.__name__ = "Unsigned32"
_CItpXuaAsRoutingContext_Object = MibTableColumn
cItpXuaAsRoutingContext = _CItpXuaAsRoutingContext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 10),
    _CItpXuaAsRoutingContext_Type()
)
cItpXuaAsRoutingContext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsRoutingContext.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsRoutingContext.setReference("1.4.2 Routing Contexts and Routing Keys in M3UA draft and 3.9.6 Routing Context in SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAsRoutingContext.setDescription("An ASP may be configured to serve more than one AS. In this case, the Routing Context parameter is exchanged between the SG and the ASP, identifying the relevant AS. The Routing Context uniquely identifies the range of traffic associated with a particular AS, which the ASP is configured to receive. There is a 1:1 relationship between a Routing Context value and a Routing Key within an AS.")


class _CItpXuaAsRkParameters_Type(Bits):
    """Custom type cItpXuaAsRkParameters based on Bits"""
    namedValues = NamedValues(
        *(("dpc", 0),
          ("opc", 1),
          ("opcMask", 2),
          ("si", 3),
          ("ssn", 4),
          ("gtt", 5),
          ("cic", 6))
    )

_CItpXuaAsRkParameters_Type.__name__ = "Bits"
_CItpXuaAsRkParameters_Object = MibTableColumn
cItpXuaAsRkParameters = _CItpXuaAsRkParameters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 11),
    _CItpXuaAsRkParameters_Type()
)
cItpXuaAsRkParameters.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsRkParameters.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsRkParameters.setDescription("The cItpXuaAsRkParameters object indicates which Routing Key parameters are valid for this AS. 'dpc' : The cItpXuaAsRkDpc is the relevant column. 'opc' : cItpXuaAsRkOpc and cItpXuaAsRkOpcMask are the relevant columns. 'opcMask' : Indicates that a mask is to be applied when the opc is specified in the routing key. If the mask is not specified then the mask is assumed to be all zeros. 'si' : The cItpXuaAsRkSi is the relevant column. 'ssn' : Indicates that a SSN is to be checked as part of the routing key. 'gtt' : The cItpXuaAsRkGtt is the relevant column. It indicates that routing key for this AS can be the result of Global Title Translation. 'cic' : The cItpXuaAsRkCicMin and cItpXuaAsRkCicMax are the relevant columns. The following combination is allowed for all si's: gtt dpc dpc + opc dpc + opc + opcMask When si equals 3 (SCCP), the following is allowed: dpc + si dpc + si + opc dpc + si + ssn dpc + si + ssn + opc When si equals 4 (TUP) or 5 (ISUP), the following is allowed: dpc + si dpc + si + opc dpc + si + cic dpc + si + cic + opc")
_CItpXuaAsRkDpc_Type = CItpTcPointCode
_CItpXuaAsRkDpc_Object = MibTableColumn
cItpXuaAsRkDpc = _CItpXuaAsRkDpc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 12),
    _CItpXuaAsRkDpc_Type()
)
cItpXuaAsRkDpc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsRkDpc.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsRkDpc.setDescription("The Destination Point Code (DPC) in the routing key for the AS. The 'dpc' bit in the cItpXuaAsRkParameters object is used to indicate whether this object's value has any current relevance.")
_CItpXuaAsRkOpc_Type = CItpTcPointCode
_CItpXuaAsRkOpc_Object = MibTableColumn
cItpXuaAsRkOpc = _CItpXuaAsRkOpc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 13),
    _CItpXuaAsRkOpc_Type()
)
cItpXuaAsRkOpc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsRkOpc.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsRkOpc.setDescription("The Origin Point Code (OPC) in the routing key for the AS. The 'opc' bit in the cItpXuaAsRkParameters object is used to indicate whether this object's value has any current relevance.")
_CItpXuaAsRkOpcMask_Type = Unsigned32
_CItpXuaAsRkOpcMask_Object = MibTableColumn
cItpXuaAsRkOpcMask = _CItpXuaAsRkOpcMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 14),
    _CItpXuaAsRkOpcMask_Type()
)
cItpXuaAsRkOpcMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsRkOpcMask.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsRkOpcMask.setDescription("The Origin Point Code (OPC) mask in the routing key for the AS. The 'opcMask' bit in the cItpXuaAsRkParameters object is used to indicate whether this object's value has any current relevance.")
_CItpXuaAsRkSi_Type = CItpTcServiceIndicator
_CItpXuaAsRkSi_Object = MibTableColumn
cItpXuaAsRkSi = _CItpXuaAsRkSi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 15),
    _CItpXuaAsRkSi_Type()
)
cItpXuaAsRkSi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsRkSi.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsRkSi.setDescription("The Service Indicator in the routing key for the AS. The 'si' bit in the cItpXuaAsRkParameters object is used to indicate whether this object's value has any current relevance.")
_CItpXuaAsRkSsn_Type = CItpTcSubSystemNumber
_CItpXuaAsRkSsn_Object = MibTableColumn
cItpXuaAsRkSsn = _CItpXuaAsRkSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 16),
    _CItpXuaAsRkSsn_Type()
)
cItpXuaAsRkSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsRkSsn.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsRkSsn.setDescription("The SubSystem Number (SSN) in routing key for the AS. The 'ssn' bit in the cItpXuaAsRkParameters object is used to indicate whether this object's value has any current relevance.")
_CItpXuaAsRkGtt_Type = TruthValue
_CItpXuaAsRkGtt_Object = MibTableColumn
cItpXuaAsRkGtt = _CItpXuaAsRkGtt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 17),
    _CItpXuaAsRkGtt_Type()
)
cItpXuaAsRkGtt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsRkGtt.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsRkGtt.setDescription("The Routing key Global Title Translation (GTT) truth value. 'true' Indicates that the GTT is enabled. 'false' Indicates that the GTT is not enabled. The 'gtt' bit in the cItpXuaAsRkParameters object is used to indicate whether this object's value has any current relevance.")


class _CItpXuaAsRkCicMin_Type(Unsigned32):
    """Custom type cItpXuaAsRkCicMin based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CItpXuaAsRkCicMin_Type.__name__ = "Unsigned32"
_CItpXuaAsRkCicMin_Object = MibTableColumn
cItpXuaAsRkCicMin = _CItpXuaAsRkCicMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 18),
    _CItpXuaAsRkCicMin_Type()
)
cItpXuaAsRkCicMin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsRkCicMin.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsRkCicMin.setDescription("The Routing key minimum CIC value. The 'cic' bit in the cItpXuaAsRkParameters object is used to indicate whether this object's value has any current relevance.")


class _CItpXuaAsRkCicMax_Type(Unsigned32):
    """Custom type cItpXuaAsRkCicMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CItpXuaAsRkCicMax_Type.__name__ = "Unsigned32"
_CItpXuaAsRkCicMax_Object = MibTableColumn
cItpXuaAsRkCicMax = _CItpXuaAsRkCicMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 19),
    _CItpXuaAsRkCicMax_Type()
)
cItpXuaAsRkCicMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsRkCicMax.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsRkCicMax.setDescription("The Routing key maximum CIC value. The 'cic' bit in the cItpXuaAsRkParameters object is used to indicate whether this object's value has any current relevance.")
_CItpXuaAsPktsFromMtp3_Type = Counter32
_CItpXuaAsPktsFromMtp3_Object = MibTableColumn
cItpXuaAsPktsFromMtp3 = _CItpXuaAsPktsFromMtp3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 20),
    _CItpXuaAsPktsFromMtp3_Type()
)
cItpXuaAsPktsFromMtp3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsPktsFromMtp3.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsPktsFromMtp3.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpXuaAsPktsFromMtp3.setDescription("The number of MSUs received from MTP3.")
_CItpXuaAsPktsToASPsOfAs_Type = Counter32
_CItpXuaAsPktsToASPsOfAs_Object = MibTableColumn
cItpXuaAsPktsToASPsOfAs = _CItpXuaAsPktsToASPsOfAs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 21),
    _CItpXuaAsPktsToASPsOfAs_Type()
)
cItpXuaAsPktsToASPsOfAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsPktsToASPsOfAs.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsPktsToASPsOfAs.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpXuaAsPktsToASPsOfAs.setDescription("The number of MSUs sent to all ASPs that are serving this AS.")
_CItpXuaAsRowStatus_Type = RowStatus
_CItpXuaAsRowStatus_Object = MibTableColumn
cItpXuaAsRowStatus = _CItpXuaAsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 22),
    _CItpXuaAsRowStatus_Type()
)
cItpXuaAsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cItpXuaAsTable following the RowStatus textual convention.")
_CItpXuaAsNetworkName_Type = CItpTcNetworkName
_CItpXuaAsNetworkName_Object = MibTableColumn
cItpXuaAsNetworkName = _CItpXuaAsNetworkName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 23),
    _CItpXuaAsNetworkName_Type()
)
cItpXuaAsNetworkName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsNetworkName.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsNetworkName.setDescription("The network name is used to indicate the network in which this signalling point is participating. One or more instances of signalling points can exist in the same physical device. This identifier will be used to correlate instances of signalling points by network. When multiple instance support is not enabled the network name will default to the null string. An octet string specified by an administrator that must be in human-readable form. The names must conform to the allowed characters that can be specified via Command Line Interface(CLI). The names cannot contain control character and should not contain leading or trailing white space.")
_CItpXuaAsNetworkAppear_Type = Unsigned32
_CItpXuaAsNetworkAppear_Object = MibTableColumn
cItpXuaAsNetworkAppear = _CItpXuaAsNetworkAppear_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 24),
    _CItpXuaAsNetworkAppear_Type()
)
cItpXuaAsNetworkAppear.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsNetworkAppear.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsNetworkAppear.setReference("1.2 Terminology section in RFC 3332 and SUA draft 16")
if mibBuilder.loadTexts:
    cItpXuaAsNetworkAppear.setDescription("The Network Appearance is a local reference shared by SG and AS that together with a point code uniquely identifies an SS7 node by indicating the specific SS7 network it belongs to. It can be used to distinguish between signaling traffic associated with different networks being sent between the SG and the ASP over a common SCTP association. An example scenario is where an SG appears as an element in multiple separate national SS7 networks and the same point code value may be reused in different networks.")


class _CItpXuaAsCongLevel_Type(Unsigned32):
    """Custom type cItpXuaAsCongLevel based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CItpXuaAsCongLevel_Type.__name__ = "Unsigned32"
_CItpXuaAsCongLevel_Object = MibTableColumn
cItpXuaAsCongLevel = _CItpXuaAsCongLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 25),
    _CItpXuaAsCongLevel_Type()
)
cItpXuaAsCongLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsCongLevel.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsCongLevel.setDescription("The current congestion level for the AS. A zero value indicates that the AS is not congested. The higher numbers indicate the higher levels of congestion. The congestion level is determined from the congestion levels of the ASPs that belong to this AS.")
_CItpXuaAsPktsToMtp3_Type = Counter32
_CItpXuaAsPktsToMtp3_Object = MibTableColumn
cItpXuaAsPktsToMtp3 = _CItpXuaAsPktsToMtp3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 26),
    _CItpXuaAsPktsToMtp3_Type()
)
cItpXuaAsPktsToMtp3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsPktsToMtp3.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsPktsToMtp3.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpXuaAsPktsToMtp3.setDescription("The number of MSUs sent to MTP3.")
_CItpXuaAsPktsFromASPsOfAs_Type = Counter32
_CItpXuaAsPktsFromASPsOfAs_Object = MibTableColumn
cItpXuaAsPktsFromASPsOfAs = _CItpXuaAsPktsFromASPsOfAs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 27),
    _CItpXuaAsPktsFromASPsOfAs_Type()
)
cItpXuaAsPktsFromASPsOfAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsPktsFromASPsOfAs.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsPktsFromASPsOfAs.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpXuaAsPktsFromASPsOfAs.setDescription("The number of MSUs received from all ASPs that are serving this AS.")
_CItpXuaAsBytesFromMtp3_Type = Counter64
_CItpXuaAsBytesFromMtp3_Object = MibTableColumn
cItpXuaAsBytesFromMtp3 = _CItpXuaAsBytesFromMtp3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 28),
    _CItpXuaAsBytesFromMtp3_Type()
)
cItpXuaAsBytesFromMtp3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsBytesFromMtp3.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsBytesFromMtp3.setUnits("Octets")
if mibBuilder.loadTexts:
    cItpXuaAsBytesFromMtp3.setDescription("The number of octets received from MTP3.")
_CItpXuaAsBytesToASPsOfAs_Type = Counter64
_CItpXuaAsBytesToASPsOfAs_Object = MibTableColumn
cItpXuaAsBytesToASPsOfAs = _CItpXuaAsBytesToASPsOfAs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 29),
    _CItpXuaAsBytesToASPsOfAs_Type()
)
cItpXuaAsBytesToASPsOfAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsBytesToASPsOfAs.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsBytesToASPsOfAs.setUnits("Octets")
if mibBuilder.loadTexts:
    cItpXuaAsBytesToASPsOfAs.setDescription("The number of octets sent to all ASPs that are serving this AS.")
_CItpXuaAsBytesToMtp3_Type = Counter64
_CItpXuaAsBytesToMtp3_Object = MibTableColumn
cItpXuaAsBytesToMtp3 = _CItpXuaAsBytesToMtp3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 30),
    _CItpXuaAsBytesToMtp3_Type()
)
cItpXuaAsBytesToMtp3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsBytesToMtp3.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsBytesToMtp3.setUnits("Octets")
if mibBuilder.loadTexts:
    cItpXuaAsBytesToMtp3.setDescription("The number of octets sent to MTP3.")
_CItpXuaAsBytesFromASPsOfAs_Type = Counter64
_CItpXuaAsBytesFromASPsOfAs_Object = MibTableColumn
cItpXuaAsBytesFromASPsOfAs = _CItpXuaAsBytesFromASPsOfAs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 8, 1, 1, 31),
    _CItpXuaAsBytesFromASPsOfAs_Type()
)
cItpXuaAsBytesFromASPsOfAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsBytesFromASPsOfAs.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsBytesFromASPsOfAs.setUnits("Octets")
if mibBuilder.loadTexts:
    cItpXuaAsBytesFromASPsOfAs.setDescription("The number of octets received from all ASPs that are serving this AS.")
_CItpXuaAspAs_ObjectIdentity = ObjectIdentity
cItpXuaAspAs = _CItpXuaAspAs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 9)
)
_CItpXuaAspAsTable_Object = MibTable
cItpXuaAspAsTable = _CItpXuaAspAsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 9, 1)
)
if mibBuilder.loadTexts:
    cItpXuaAspAsTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspAsTable.setDescription("A table of M3UA/SUA ASP-AS entries. An ASP can serve one or more ASes. For each AS that it serves, the ASP maintains the state information. Entries are added to this table via cItpXuaAspAsRowStatus in accordance with the RowStatus convention.")
_CItpXuaAspAsTableEntry_Object = MibTableRow
cItpXuaAspAsTableEntry = _CItpXuaAspAsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 9, 1, 1)
)
cItpXuaAspAsTableEntry.setIndexNames(
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaAspName"),
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaAspAsName"),
)
if mibBuilder.loadTexts:
    cItpXuaAspAsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspAsTableEntry.setDescription("A list of M3UA/SUA ASP-AS attributes.")
_CItpXuaAspAsName_Type = CItpTcXuaName
_CItpXuaAspAsName_Object = MibTableColumn
cItpXuaAspAsName = _CItpXuaAspAsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 9, 1, 1, 1),
    _CItpXuaAspAsName_Type()
)
cItpXuaAspAsName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpXuaAspAsName.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspAsName.setDescription("The Application Server name.")
_CItpXuaAspAsState_Type = CItpXuaAspState
_CItpXuaAspAsState_Object = MibTableColumn
cItpXuaAspAsState = _CItpXuaAspAsState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 9, 1, 1, 2),
    _CItpXuaAspAsState_Type()
)
cItpXuaAspAsState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspAsState.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspAsState.setReference("4.3.1 ASP States in M3UA/SUA draft.")
if mibBuilder.loadTexts:
    cItpXuaAspAsState.setDescription("The state of the ASP that serves this AS.")
_CItpXuaAspAsActiveTS_Type = TimeTicks
_CItpXuaAspAsActiveTS_Object = MibTableColumn
cItpXuaAspAsActiveTS = _CItpXuaAspAsActiveTS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 9, 1, 1, 3),
    _CItpXuaAspAsActiveTS_Type()
)
cItpXuaAspAsActiveTS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAspAsActiveTS.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspAsActiveTS.setDescription("The value of system timestamp at the time when this ASP became active with respect to the specified AS. If the ASP is not active with respect to the specified AS this object will contain a value of zero.")
_CItpXuaAspAsRowStatus_Type = RowStatus
_CItpXuaAspAsRowStatus_Object = MibTableColumn
cItpXuaAspAsRowStatus = _CItpXuaAspAsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 9, 1, 1, 4),
    _CItpXuaAspAsRowStatus_Type()
)
cItpXuaAspAsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAspAsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspAsRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cItpXuaAspAsTable following the RowStatus textual convention.")


class _CItpXuaAspAsWeight_Type(Unsigned32):
    """Custom type cItpXuaAspAsWeight based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CItpXuaAspAsWeight_Type.__name__ = "Unsigned32"
_CItpXuaAspAsWeight_Object = MibTableColumn
cItpXuaAspAsWeight = _CItpXuaAspAsWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 9, 1, 1, 5),
    _CItpXuaAspAsWeight_Type()
)
cItpXuaAspAsWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAspAsWeight.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspAsWeight.setDescription("When cItpXuaAsTrafMode specifies 'loadRndRobind', this object specifies the weight which is used in Weighted Round Robin algorithm. The default is 1. When the weight is 0, this particular ASP is selected only when there are no other active ASPs with a non-zero weight.")
_CItpXuaMIBNotifObjects_ObjectIdentity = ObjectIdentity
cItpXuaMIBNotifObjects = _CItpXuaMIBNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 10)
)
_CItpXuaSgmDisplayName_Type = CItpTcXuaName
_CItpXuaSgmDisplayName_Object = MibScalar
cItpXuaSgmDisplayName = _CItpXuaSgmDisplayName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 10, 1),
    _CItpXuaSgmDisplayName_Type()
)
cItpXuaSgmDisplayName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cItpXuaSgmDisplayName.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmDisplayName.setDescription("This object identifies the SG Mate name associated with the ciscoItpXuaSgmStateChange notification.")
_CItpXuaAspDisplayName_Type = CItpTcXuaName
_CItpXuaAspDisplayName_Object = MibScalar
cItpXuaAspDisplayName = _CItpXuaAspDisplayName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 10, 2),
    _CItpXuaAspDisplayName_Type()
)
cItpXuaAspDisplayName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cItpXuaAspDisplayName.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAspDisplayName.setDescription("This object identifies the ASP name associated with the ciscoItpXuaAspStateChange notification.")
_CItpXuaAsDisplayName_Type = CItpTcXuaName
_CItpXuaAsDisplayName_Object = MibScalar
cItpXuaAsDisplayName = _CItpXuaAsDisplayName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 10, 3),
    _CItpXuaAsDisplayName_Type()
)
cItpXuaAsDisplayName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cItpXuaAsDisplayName.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsDisplayName.setDescription("This object identifies the AS name associated with the ciscoItpXuaAspStateChange and ciscoItpXuaAsStateChange notifications.")
_CItpXuaSgmRemoteIp_ObjectIdentity = ObjectIdentity
cItpXuaSgmRemoteIp = _CItpXuaSgmRemoteIp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 11)
)
_CItpXuaSgmRemoteIpTable_Object = MibTable
cItpXuaSgmRemoteIpTable = _CItpXuaSgmRemoteIpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 11, 1)
)
if mibBuilder.loadTexts:
    cItpXuaSgmRemoteIpTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmRemoteIpTable.setDescription("A table of Remote IP addresses for the Signaling Gateway Mate (SGM). For a given SGM, there can be multiple remote IP addresses which are used for the multi-homing feature of the SCTP associations. Entries are added to this table via cItpXuaSgmRemoteIpRowStatus in accordance with the RowStatus convention.")
_CItpXuaSgmRemoteIpTableEntry_Object = MibTableRow
cItpXuaSgmRemoteIpTableEntry = _CItpXuaSgmRemoteIpTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 11, 1, 1)
)
cItpXuaSgmRemoteIpTableEntry.setIndexNames(
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaSgmName"),
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaSgmAddrNum"),
)
if mibBuilder.loadTexts:
    cItpXuaSgmRemoteIpTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmRemoteIpTableEntry.setDescription("A list of Remote IP addresses for the Signaling Gateway Mate.")


class _CItpXuaSgmAddrNum_Type(Unsigned32):
    """Custom type cItpXuaSgmAddrNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CItpXuaSgmAddrNum_Type.__name__ = "Unsigned32"
_CItpXuaSgmAddrNum_Object = MibTableColumn
cItpXuaSgmAddrNum = _CItpXuaSgmAddrNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 11, 1, 1, 1),
    _CItpXuaSgmAddrNum_Type()
)
cItpXuaSgmAddrNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpXuaSgmAddrNum.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmAddrNum.setDescription("This object specifies the index for the SGM's remote IP address. The SGM Name in cItpXuaSgmName specifies the SGM.")
_CItpXuaSgmRemoteIpType_Type = InetAddressType
_CItpXuaSgmRemoteIpType_Object = MibTableColumn
cItpXuaSgmRemoteIpType = _CItpXuaSgmRemoteIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 11, 1, 1, 2),
    _CItpXuaSgmRemoteIpType_Type()
)
cItpXuaSgmRemoteIpType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaSgmRemoteIpType.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmRemoteIpType.setDescription("This object contains the type of the remote IP address used to create the association supporting this SGM.")
_CItpXuaSgmRemoteIpAddr_Type = InetAddress
_CItpXuaSgmRemoteIpAddr_Object = MibTableColumn
cItpXuaSgmRemoteIpAddr = _CItpXuaSgmRemoteIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 11, 1, 1, 3),
    _CItpXuaSgmRemoteIpAddr_Type()
)
cItpXuaSgmRemoteIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaSgmRemoteIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmRemoteIpAddr.setDescription("This object contains the remote IP address used to create the association supporting this SGM.")
_CItpXuaSgmRemoteIpRowStatus_Type = RowStatus
_CItpXuaSgmRemoteIpRowStatus_Object = MibTableColumn
cItpXuaSgmRemoteIpRowStatus = _CItpXuaSgmRemoteIpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 11, 1, 1, 4),
    _CItpXuaSgmRemoteIpRowStatus_Type()
)
cItpXuaSgmRemoteIpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaSgmRemoteIpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmRemoteIpRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cItpXuaSgmRemoteIpTable following the RowStatus textual convention.")
_CItpXuaSgmRemoteIpDestState_Type = CItpXuaRemoteIpDestState
_CItpXuaSgmRemoteIpDestState_Object = MibTableColumn
cItpXuaSgmRemoteIpDestState = _CItpXuaSgmRemoteIpDestState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 11, 1, 1, 5),
    _CItpXuaSgmRemoteIpDestState_Type()
)
cItpXuaSgmRemoteIpDestState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaSgmRemoteIpDestState.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaSgmRemoteIpDestState.setDescription("This object contains the remote IP interface state that is used to create the association supporting this Signalling Gateway Mate.")
_CItpXuaASRoute_ObjectIdentity = ObjectIdentity
cItpXuaASRoute = _CItpXuaASRoute_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12)
)
_CItpXuaASRouteTable_Object = MibTable
cItpXuaASRouteTable = _CItpXuaASRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1)
)
if mibBuilder.loadTexts:
    cItpXuaASRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaASRouteTable.setDescription("A table of routes for remote point-codes using ASs defined on this ITP node. Entries are added to this table via cItpXuaASRouteRowStatus in accordance with the RowStatus convention.")
_CItpXuaASRouteTableEntry_Object = MibTableRow
cItpXuaASRouteTableEntry = _CItpXuaASRouteTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1)
)
cItpXuaASRouteTableEntry.setIndexNames(
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaAsrName"),
)
if mibBuilder.loadTexts:
    cItpXuaASRouteTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaASRouteTableEntry.setDescription("A list of routes for remote point-codes using ASs.")
_CItpXuaAsrName_Type = CItpTcXuaName
_CItpXuaAsrName_Object = MibTableColumn
cItpXuaAsrName = _CItpXuaAsrName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 1),
    _CItpXuaAsrName_Type()
)
cItpXuaAsrName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpXuaAsrName.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrName.setDescription("The ASRoute name. This name has only local significance.")
_CItpXuaAsrNetwork_Type = CItpTcNetworkName
_CItpXuaAsrNetwork_Object = MibTableColumn
cItpXuaAsrNetwork = _CItpXuaAsrNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 2),
    _CItpXuaAsrNetwork_Type()
)
cItpXuaAsrNetwork.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrNetwork.setDescription("The network name is used to indicate the network in which this signalling point is participating. One or more instances of signalling points can exist in the same physical device. This identifier will be used to correlate instances of signalling points by network. When multiple instance support is not enabled the network name will default to the null string. An octet string specified by an administrator that must be in human-readable form. The names must conform to the allowed characters that can be specified via Command Line Interface(CLI). The names cannot contain control character and should not contain leading or trailing white space.")
_CItpXuaAsrProtocol_Type = CItpXuaProtocol
_CItpXuaAsrProtocol_Object = MibTableColumn
cItpXuaAsrProtocol = _CItpXuaAsrProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 3),
    _CItpXuaAsrProtocol_Type()
)
cItpXuaAsrProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsrProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrProtocol.setDescription("The protocol used by this ASRoute.")


class _CItpXuaAsrRoutingContext_Type(Unsigned32):
    """Custom type cItpXuaAsrRoutingContext based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CItpXuaAsrRoutingContext_Type.__name__ = "Unsigned32"
_CItpXuaAsrRoutingContext_Object = MibTableColumn
cItpXuaAsrRoutingContext = _CItpXuaAsrRoutingContext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 4),
    _CItpXuaAsrRoutingContext_Type()
)
cItpXuaAsrRoutingContext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrRoutingContext.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrRoutingContext.setDescription("An AS may be configured to serve more than one ASRoute. In this case, the Routing Context parameter is exchanged between the SG and the ASP, identifying the relevant AS. The Routing Context uniquely identifies the range of traffic associated with a particular AS, which the ASP is configured to receive.")
_CItpXuaAsrDpc_Type = CItpTcPointCode
_CItpXuaAsrDpc_Object = MibTableColumn
cItpXuaAsrDpc = _CItpXuaAsrDpc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 5),
    _CItpXuaAsrDpc_Type()
)
cItpXuaAsrDpc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsrDpc.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrDpc.setDescription("The Destination Point Code (DPC) in the routing key for the ASRoute.")


class _CItpXuaAsrShut_Type(TruthValue):
    """Custom type cItpXuaAsrShut based on TruthValue"""
    defaultValue = 2


_CItpXuaAsrShut_Type.__name__ = "TruthValue"
_CItpXuaAsrShut_Object = MibTableColumn
cItpXuaAsrShut = _CItpXuaAsrShut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 6),
    _CItpXuaAsrShut_Type()
)
cItpXuaAsrShut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsrShut.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrShut.setDescription("The ASRoute Shut truth value. 'true' Indicates that the ASRoute has been shutdown by an administrative action. 'false' Indicates that the ASRoute is not shutdown.")
_CItpXuaAsrSgmateState_Type = CItpXuaRouteState
_CItpXuaAsrSgmateState_Object = MibTableColumn
cItpXuaAsrSgmateState = _CItpXuaAsrSgmateState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 7),
    _CItpXuaAsrSgmateState_Type()
)
cItpXuaAsrSgmateState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmateState.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmateState.setDescription("The ASRoute state on the mated Signalling Gateway. This object provides the status of an ASRoute as provided by the Signalling Gateway Mated Protocol. This object can be used by the NMS to assist in problem determination. Each Signaling Gateway Mated pair should have same definitions. This allows the NMS examine the status ASRoute from the perspective of each Signalling Gateway. If the definitions are different on the mated pairs the NMS will be unable to determine the relationships between the ASRoutes and mated pairs.")


class _CItpXuaAsrSgmatePriority_Type(Unsigned32):
    """Custom type cItpXuaAsrSgmatePriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 9),
    )


_CItpXuaAsrSgmatePriority_Type.__name__ = "Unsigned32"
_CItpXuaAsrSgmatePriority_Object = MibTableColumn
cItpXuaAsrSgmatePriority = _CItpXuaAsrSgmatePriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 8),
    _CItpXuaAsrSgmatePriority_Type()
)
cItpXuaAsrSgmatePriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmatePriority.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmatePriority.setDescription("The ASRoute priority on the mated Signalling Gateway.")
_CItpXuaAsrOutbPktsRcvd_Type = Counter32
_CItpXuaAsrOutbPktsRcvd_Object = MibTableColumn
cItpXuaAsrOutbPktsRcvd = _CItpXuaAsrOutbPktsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 9),
    _CItpXuaAsrOutbPktsRcvd_Type()
)
cItpXuaAsrOutbPktsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrOutbPktsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrOutbPktsRcvd.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpXuaAsrOutbPktsRcvd.setDescription("The number of outbound MSUs received from MTP3.")
_CItpXuaAsrOutbByteRcvd_Type = Counter64
_CItpXuaAsrOutbByteRcvd_Object = MibTableColumn
cItpXuaAsrOutbByteRcvd = _CItpXuaAsrOutbByteRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 10),
    _CItpXuaAsrOutbByteRcvd_Type()
)
cItpXuaAsrOutbByteRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrOutbByteRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrOutbByteRcvd.setUnits("Octets")
if mibBuilder.loadTexts:
    cItpXuaAsrOutbByteRcvd.setDescription("The number of outbound data byte received from MTP3.")
_CItpXuaAsrOutbPktsSent_Type = Counter32
_CItpXuaAsrOutbPktsSent_Object = MibTableColumn
cItpXuaAsrOutbPktsSent = _CItpXuaAsrOutbPktsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 11),
    _CItpXuaAsrOutbPktsSent_Type()
)
cItpXuaAsrOutbPktsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrOutbPktsSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrOutbPktsSent.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpXuaAsrOutbPktsSent.setDescription("The number of outbound MSUs sent to this ASroute.")
_CItpXuaAsrOutbByteSent_Type = Counter64
_CItpXuaAsrOutbByteSent_Object = MibTableColumn
cItpXuaAsrOutbByteSent = _CItpXuaAsrOutbByteSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 12),
    _CItpXuaAsrOutbByteSent_Type()
)
cItpXuaAsrOutbByteSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrOutbByteSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrOutbByteSent.setUnits("Octets")
if mibBuilder.loadTexts:
    cItpXuaAsrOutbByteSent.setDescription("The number of outbound data byte sent to this ASRoute.")
_CItpXuaAsrSgmateDunaRcvd_Type = Counter32
_CItpXuaAsrSgmateDunaRcvd_Object = MibTableColumn
cItpXuaAsrSgmateDunaRcvd = _CItpXuaAsrSgmateDunaRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 13),
    _CItpXuaAsrSgmateDunaRcvd_Type()
)
cItpXuaAsrSgmateDunaRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmateDunaRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmateDunaRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmateDunaRcvd.setDescription("The number of Destination Unavailable (DUNA) messages received by the SG Mate.")
_CItpXuaAsrSgmateDavaRcvd_Type = Counter32
_CItpXuaAsrSgmateDavaRcvd_Object = MibTableColumn
cItpXuaAsrSgmateDavaRcvd = _CItpXuaAsrSgmateDavaRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 14),
    _CItpXuaAsrSgmateDavaRcvd_Type()
)
cItpXuaAsrSgmateDavaRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmateDavaRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmateDavaRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmateDavaRcvd.setDescription("The number of Destination Available (DAVA) messages received by the SG Mate.")
_CItpXuaAsrSgmateDrstRcvd_Type = Counter32
_CItpXuaAsrSgmateDrstRcvd_Object = MibTableColumn
cItpXuaAsrSgmateDrstRcvd = _CItpXuaAsrSgmateDrstRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 15),
    _CItpXuaAsrSgmateDrstRcvd_Type()
)
cItpXuaAsrSgmateDrstRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmateDrstRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmateDrstRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAsrSgmateDrstRcvd.setDescription("The number of Destination Restricted (DRST) messages received by the SG Mate.")
_CItpXuaAsrRowStatus_Type = RowStatus
_CItpXuaAsrRowStatus_Object = MibTableColumn
cItpXuaAsrRowStatus = _CItpXuaAsrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 12, 1, 1, 16),
    _CItpXuaAsrRowStatus_Type()
)
cItpXuaAsrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cItpXuaASRouteTable following the RowStatus textual convention.")
_CItpXuaASRouteAs_ObjectIdentity = ObjectIdentity
cItpXuaASRouteAs = _CItpXuaASRouteAs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13)
)
_CItpXuaASRouteAsTable_Object = MibTable
cItpXuaASRouteAsTable = _CItpXuaASRouteAsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1)
)
if mibBuilder.loadTexts:
    cItpXuaASRouteAsTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaASRouteAsTable.setDescription("A table of routes for remote point-codes using ASs defined on this ITP node. Entries are added to this table via cItpXuaASRouteRowStatus in accordance with the RowStatus convention.")
_CItpXuaASRouteAsTableEntry_Object = MibTableRow
cItpXuaASRouteAsTableEntry = _CItpXuaASRouteAsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1, 1)
)
cItpXuaASRouteAsTableEntry.setIndexNames(
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaAsrName"),
    (0, "CISCO-ITP-XUA-MIB", "cItpXuaAsrAsName"),
)
if mibBuilder.loadTexts:
    cItpXuaASRouteAsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaASRouteAsTableEntry.setDescription("A list of ASs for ASRoute.")
_CItpXuaAsrAsName_Type = CItpTcXuaName
_CItpXuaAsrAsName_Object = MibTableColumn
cItpXuaAsrAsName = _CItpXuaAsrAsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1, 1, 1),
    _CItpXuaAsrAsName_Type()
)
cItpXuaAsrAsName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpXuaAsrAsName.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrAsName.setDescription("The Application Server name.")


class _CItpXuaAsrAsPriority_Type(Unsigned32):
    """Custom type cItpXuaAsrAsPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 9),
    )


_CItpXuaAsrAsPriority_Type.__name__ = "Unsigned32"
_CItpXuaAsrAsPriority_Object = MibTableColumn
cItpXuaAsrAsPriority = _CItpXuaAsrAsPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1, 1, 2),
    _CItpXuaAsrAsPriority_Type()
)
cItpXuaAsrAsPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrAsPriority.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrAsPriority.setDescription("The priority of this AS in the ASRoute.")
_CItpXuaAsrAsState_Type = CItpXuaRouteState
_CItpXuaAsrAsState_Object = MibTableColumn
cItpXuaAsrAsState = _CItpXuaAsrAsState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1, 1, 3),
    _CItpXuaAsrAsState_Type()
)
cItpXuaAsrAsState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrAsState.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrAsState.setDescription("The AS state in the ASRoute.")
_CItpXuaAsrAsOutbPktsRcvd_Type = Counter32
_CItpXuaAsrAsOutbPktsRcvd_Object = MibTableColumn
cItpXuaAsrAsOutbPktsRcvd = _CItpXuaAsrAsOutbPktsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1, 1, 4),
    _CItpXuaAsrAsOutbPktsRcvd_Type()
)
cItpXuaAsrAsOutbPktsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrAsOutbPktsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrAsOutbPktsRcvd.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpXuaAsrAsOutbPktsRcvd.setDescription("The number of outbound MSUs received from MTP3 for this AS.")
_CItpXuaAsrAsOutbByteRcvd_Type = Counter64
_CItpXuaAsrAsOutbByteRcvd_Object = MibTableColumn
cItpXuaAsrAsOutbByteRcvd = _CItpXuaAsrAsOutbByteRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1, 1, 5),
    _CItpXuaAsrAsOutbByteRcvd_Type()
)
cItpXuaAsrAsOutbByteRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrAsOutbByteRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrAsOutbByteRcvd.setUnits("Octets")
if mibBuilder.loadTexts:
    cItpXuaAsrAsOutbByteRcvd.setDescription("The number of outbound data byte received from MTP3 for this AS.")
_CItpXuaAsrAsOutbPktsSent_Type = Counter32
_CItpXuaAsrAsOutbPktsSent_Object = MibTableColumn
cItpXuaAsrAsOutbPktsSent = _CItpXuaAsrAsOutbPktsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1, 1, 6),
    _CItpXuaAsrAsOutbPktsSent_Type()
)
cItpXuaAsrAsOutbPktsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrAsOutbPktsSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrAsOutbPktsSent.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpXuaAsrAsOutbPktsSent.setDescription("The number of outbound MSUs sent to this AS in the ASroute.")
_CItpXuaAsrAsOutbByteSent_Type = Counter64
_CItpXuaAsrAsOutbByteSent_Object = MibTableColumn
cItpXuaAsrAsOutbByteSent = _CItpXuaAsrAsOutbByteSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1, 1, 7),
    _CItpXuaAsrAsOutbByteSent_Type()
)
cItpXuaAsrAsOutbByteSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrAsOutbByteSent.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrAsOutbByteSent.setUnits("Octets")
if mibBuilder.loadTexts:
    cItpXuaAsrAsOutbByteSent.setDescription("The number of outbound data byte sent to this AS in the ASRoute.")
_CItpXuaAsrAsDunaRcvd_Type = Counter32
_CItpXuaAsrAsDunaRcvd_Object = MibTableColumn
cItpXuaAsrAsDunaRcvd = _CItpXuaAsrAsDunaRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1, 1, 8),
    _CItpXuaAsrAsDunaRcvd_Type()
)
cItpXuaAsrAsDunaRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrAsDunaRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrAsDunaRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAsrAsDunaRcvd.setDescription("The number of Destination Unavailable (DUNA) messages received by this AS in the ASRoute.")
_CItpXuaAsrAsDavaRcvd_Type = Counter32
_CItpXuaAsrAsDavaRcvd_Object = MibTableColumn
cItpXuaAsrAsDavaRcvd = _CItpXuaAsrAsDavaRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1, 1, 9),
    _CItpXuaAsrAsDavaRcvd_Type()
)
cItpXuaAsrAsDavaRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrAsDavaRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrAsDavaRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAsrAsDavaRcvd.setDescription("The number of Destination Available (DAVA) messages received by this AS in the ASRoute.")
_CItpXuaAsrAsDrstRcvd_Type = Counter32
_CItpXuaAsrAsDrstRcvd_Object = MibTableColumn
cItpXuaAsrAsDrstRcvd = _CItpXuaAsrAsDrstRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1, 1, 10),
    _CItpXuaAsrAsDrstRcvd_Type()
)
cItpXuaAsrAsDrstRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpXuaAsrAsDrstRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrAsDrstRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cItpXuaAsrAsDrstRcvd.setDescription("The number of Destination Restricted (DRST) messages received by this AS in the ASRoute.")
_CItpXuaAsrAsRowStatus_Type = RowStatus
_CItpXuaAsrAsRowStatus_Object = MibTableColumn
cItpXuaAsrAsRowStatus = _CItpXuaAsrAsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 1, 13, 1, 1, 11),
    _CItpXuaAsrAsRowStatus_Type()
)
cItpXuaAsrAsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpXuaAsrAsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cItpXuaAsrAsRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cItpXuaASRouteAsTable following the RowStatus textual convention.")
_CiscoItpXuaConformance_ObjectIdentity = ObjectIdentity
ciscoItpXuaConformance = _CiscoItpXuaConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2)
)
_CiscoItpXuaMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoItpXuaMIBCompliances = _CiscoItpXuaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 1)
)
_CiscoItpXuaMIBGroups_ObjectIdentity = ObjectIdentity
ciscoItpXuaMIBGroups = _CiscoItpXuaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2)
)
_CiscoItpXuaSup1Groups_ObjectIdentity = ObjectIdentity
ciscoItpXuaSup1Groups = _CiscoItpXuaSup1Groups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 3)
)

# Managed Objects groups

ciscoItpXuaScalarsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 1)
)
ciscoItpXuaScalarsGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaInstConfigLastChanged"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmConfigLastChanged"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspConfigLastChanged"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsConfigLastChanged"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaStateChangeNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaScalarsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaScalarsGroup.setDescription("M3UA/SUA main objects.")

ciscoItpXuaInstGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 2)
)
ciscoItpXuaInstGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaInstProtocol"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaInstShut"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaInstActiveASPs"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaInstRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaInstGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoItpXuaInstGroup.setDescription("M3UA/SUA Instance objects.")

ciscoItpXuaInstLocalIpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 3)
)
ciscoItpXuaInstLocalIpGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaInstLocalIpType"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaInstLocalIpAddr"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaInstLocalIpRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaInstLocalIpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaInstLocalIpGroup.setDescription("The Local IP address for M3UA/SUA Instance objects.")

ciscoItpXuaSgmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 4)
)
ciscoItpXuaSgmGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaSgmAssocId"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmLocalPort"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmRemotePort"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmShut"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmActiveTS"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmQosClass"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmPassive"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaSgmGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoItpXuaSgmGroup.setDescription("SG Mate objects.")

ciscoItpXuaAspGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 5)
)
ciscoItpXuaAspGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAspAssocId"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspLocalPort"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspRemotePort"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspProtocol"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspShut"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspBlocked"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspQosClass"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspIdentifier"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoItpXuaAspGroup.setDescription("M3UA/SUA ASP objects.")

ciscoItpXuaAspRemoteIpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 6)
)
ciscoItpXuaAspRemoteIpGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAspRemoteIpType"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspRemoteIpAddr"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspRemoteIpRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspRemoteIpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaAspRemoteIpGroup.setDescription("Remote IP address for M3UA/SUA ASP objects.")

ciscoItpXuaAspStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 7)
)
ciscoItpXuaAspStatsGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAspPktsFromAsp"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspPktsToAsp"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspPktsFromMtp3"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspPktsToMtp3"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspASPUPsRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspASPUPACKsSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspASPDNsRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspASPDNACKsSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspASPACsRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspASPACACKsSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspASPIAsRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspASPIAACKsSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspErrorsRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspErrorsSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspNotifysSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDUNAsRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDUNAsSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDAVAsRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDAVAsSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDUPUsRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDUPUsSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDAUDsRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDAUDsSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspSCON0sRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspSCON1sRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspSCON2sRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspSCON3sRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspSCON0sSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspSCON1sSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspSCON2sSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspSCON3sSent"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaAspStatsGroup.setDescription("M3UA/SUA ASP Statistics objects.")

ciscoItpXuaAsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 8)
)
ciscoItpXuaAsGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAsProtocol"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsShut"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsStateOnSgMate"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsActiveTS"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsQosClass"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsTrafMode"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRerouting"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRoutingContext"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkParameters"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkDpc"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkOpc"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkOpcMask"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkSi"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkSsn"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkGtt"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkCicMin"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkCicMax"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsPktsFromMtp3"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsPktsToASPsOfAs"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoItpXuaAsGroup.setDescription("M3UA/SUA AS objects.")

ciscoItpXuaAspAsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 9)
)
ciscoItpXuaAspAsGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAspAsState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspAsActiveTS"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspAsRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspAsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoItpXuaAspAsGroup.setDescription("M3UA/SUA ASP-AS objects.")

ciscoItpXuaNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 10)
)
ciscoItpXuaNotifObjectsGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaSgmDisplayName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDisplayName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsDisplayName"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaNotifObjectsGroup.setDescription("M3UA/SUA notification objects.")

ciscoItpXuaSgmGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 12)
)
ciscoItpXuaSgmGroupRev1.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaSgmAssocId"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmLocalPort"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmRemotePort"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmShut"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmActiveTS"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmQosClass"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmPassive"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmRowStatus"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmCongLevel"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaSgmGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaSgmGroupRev1.setDescription("SG Mate objects.")

ciscoItpXuaAspGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 13)
)
ciscoItpXuaAspGroupRev1.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAspAssocId"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspLocalPort"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspRemotePort"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspProtocol"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspShut"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspBlocked"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspQosClass"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspIdentifier"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspRowStatus"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspCongLevel"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoItpXuaAspGroupRev1.setDescription("M3UA/SUA ASP objects.")

ciscoItpXuaSgmRemoteIpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 15)
)
ciscoItpXuaSgmRemoteIpGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaSgmRemoteIpType"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmRemoteIpAddr"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmRemoteIpRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaSgmRemoteIpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaSgmRemoteIpGroup.setDescription("Remote IP address for the Signaling Gateway Mate.")

ciscoItpXuaInstGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 16)
)
ciscoItpXuaInstGroupRev2.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaInstProtocol"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaInstShut"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaInstActiveASPs"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaInstRowStatus"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaInstOffload"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaInstOffloadSlot"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaInstGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaInstGroupRev2.setDescription("M3UA/SUA Instance objects.")

ciscoItpXuaAspGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 17)
)
ciscoItpXuaAspGroupRev2.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAspLocalPort"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspRemotePort"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspProtocol"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspShut"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspBlocked"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspQosClass"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspIdentifier"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspRowStatus"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspCongLevel"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspAssocIdU32"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaAspGroupRev2.setDescription("M3UA/SUA ASP objects.")

ciscoItpXuaAsGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 18)
)
ciscoItpXuaAsGroupRev2.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAsProtocol"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsShut"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsStateOnSgMate"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsActiveTS"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsQosClass"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsTrafMode"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRerouting"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRoutingContext"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkParameters"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkDpc"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkOpc"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkOpcMask"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkSi"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkSsn"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkGtt"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkCicMin"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkCicMax"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsPktsFromMtp3"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsPktsToASPsOfAs"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRowStatus"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsNetworkName"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAsGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoItpXuaAsGroupRev2.setDescription("M3UA/SUA AS objects.")

ciscoItpXuaAsGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 19)
)
ciscoItpXuaAsGroupRev3.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAsProtocol"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsShut"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsStateOnSgMate"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsActiveTS"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsQosClass"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsTrafMode"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRerouting"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRoutingContext"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkParameters"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkDpc"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkOpc"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkOpcMask"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkSi"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkSsn"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkGtt"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkCicMin"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRkCicMax"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsPktsFromMtp3"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsPktsToASPsOfAs"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsRowStatus"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsNetworkName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsNetworkAppear"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsCongLevel"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAsGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaAsGroupRev3.setDescription("M3UA/SUA AS objects.")

ciscoItpXuaAspAsGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 20)
)
ciscoItpXuaAspAsGroupRev3.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAspAsState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspAsActiveTS"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspAsRowStatus"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspAsWeight"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspAsGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaAspAsGroupRev3.setDescription("M3UA/SUA ASP-AS objects.")

ciscoItpXuaAsrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 21)
)
ciscoItpXuaAsrGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAsrNetwork"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrProtocol"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrRoutingContext"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrDpc"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrShut"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrSgmateState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrSgmatePriority"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrOutbPktsRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrOutbByteRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrOutbPktsSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrOutbByteSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrSgmateDunaRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrSgmateDavaRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrSgmateDrstRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAsrGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaAsrGroup.setDescription("ASRoute objects.")

ciscoItpXuaAsrAsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 22)
)
ciscoItpXuaAsrAsGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAsrAsPriority"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrAsState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrAsOutbPktsRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrAsOutbByteRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrAsOutbPktsSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrAsOutbByteSent"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrAsDunaRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrAsDavaRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrAsDrstRcvd"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsrAsRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAsrAsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaAsrAsGroup.setDescription("ASRoute-AS objects.")

ciscoItpXuaSgmGroupSup1Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 3, 1)
)
ciscoItpXuaSgmGroupSup1Group.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaSgmAssocState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmAssocFailedReason"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaSgmGroupSup1Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaSgmGroupSup1Group.setDescription("SG Mate Supplemental objects to ciscoItpXuaSgmGroupRev1.")

ciscoItpXuaSgmRemoteIpSup1Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 3, 2)
)
ciscoItpXuaSgmRemoteIpSup1Group.setObjects(
    ("CISCO-ITP-XUA-MIB", "cItpXuaSgmRemoteIpDestState")
)
if mibBuilder.loadTexts:
    ciscoItpXuaSgmRemoteIpSup1Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaSgmRemoteIpSup1Group.setDescription("SG Mate supplemental object to ciscoItpXuaSgmRemoteIpGroup.")

ciscoItpXuaAspSup1Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 3, 3)
)
ciscoItpXuaAspSup1Group.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAspAssocState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspAssocFailedReason"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspSup1Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaAspSup1Group.setDescription("M3UA/SUA ASP supplemental objects to ciscoItpXuaAspGroupRev2.")

ciscoItpXuaAspRemoteIpSup1Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 3, 4)
)
ciscoItpXuaAspRemoteIpSup1Group.setObjects(
    ("CISCO-ITP-XUA-MIB", "cItpXuaAspRemoteIpDestState")
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspRemoteIpSup1Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaAspRemoteIpSup1Group.setDescription("M3UA/SUA ASP supplemental objects to ciscoItpXuaAspRemoteIpGroup.")

ciscoItpXuaInstGroupSup1Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 3, 6)
)
ciscoItpXuaInstGroupSup1Group.setObjects(
    ("CISCO-ITP-XUA-MIB", "cItpXuaInstOffProcNumber")
)
if mibBuilder.loadTexts:
    ciscoItpXuaInstGroupSup1Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaInstGroupSup1Group.setDescription("M3UA/SUA Instance supplemental objects to ciscoItpXuaInstGroupRev2.")

ciscoItpXuaAsSup1Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 3, 7)
)
ciscoItpXuaAsSup1Group.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAsPktsToMtp3"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsPktsFromASPsOfAs"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsBytesFromMtp3"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsBytesToASPsOfAs"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsBytesToMtp3"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsBytesFromASPsOfAs"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAsSup1Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaAsSup1Group.setDescription("M3UA/SUA AS supplemental objects to ciscoItpXuaAsGroupRev3.")

ciscoItpXuaAspStatsSup1Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 3, 8)
)
ciscoItpXuaAspStatsSup1Group.setObjects(
      *(("CISCO-ITP-XUA-MIB", "cItpXuaAspBytesFromAsp"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspBytesToAsp"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspBytesFromMtp3"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspBytesToMtp3"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspStatsSup1Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpXuaAspStatsSup1Group.setDescription("M3UA/SUA ASP supplemental objects to ciscoItpXuaAspStatsGroup.")


# Notification objects

ciscoItpXuaAspStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 0, 1)
)
ciscoItpXuaAspStateChange.setObjects(
      *(("CISCO-ITP-SP-MIB", "cItpSpCLLICode"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDisplayName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsDisplayName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspAsState"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaAspStateChange.setDescription("The notification generated when an ASP changes to a new state. The value of cItpXuaAspAsState indicates the new state for the ASP that is serving the AS specified by cItpXuaAsDisplayName.")

ciscoItpXuaSgmStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 0, 2)
)
ciscoItpXuaSgmStateChange.setObjects(
      *(("CISCO-ITP-SP-MIB", "cItpSpCLLICode"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmDisplayName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmState"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaSgmStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaSgmStateChange.setDescription("The notification generated when an SG Mate changes to a new state. The value of cItpXuaSgmState indicates the new state for the SG Mate.")

ciscoItpXuaAsStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 0, 3)
)
ciscoItpXuaAsStateChange.setObjects(
      *(("CISCO-ITP-SP-MIB", "cItpSpCLLICode"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsDisplayName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAsState"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAsStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaAsStateChange.setDescription("The notification generated when an AS changes to a new state. The value of cItpXuaAsState indicates the new state for the AS.")

ciscoItpXuaAspCongChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 0, 4)
)
ciscoItpXuaAspCongChange.setObjects(
      *(("CISCO-ITP-SP-MIB", "cItpSpCLLICode"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDisplayName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspCongLevel"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspCongChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaAspCongChange.setDescription("The notification generated when an ASP changes to a new congestion level. The value of cItpXuaAspCongLevel indicates the new congetion level for the ASP.")

ciscoItpXuaSgmCongChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 0, 5)
)
ciscoItpXuaSgmCongChange.setObjects(
      *(("CISCO-ITP-SP-MIB", "cItpSpCLLICode"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmDisplayName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmCongLevel"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaSgmCongChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaSgmCongChange.setDescription("The notification generated when an SG Mate changes to a new congestion level. The value of cItpXuaSgmCongLevel indicates the new congetion level for the SG Mate.")

ciscoItpXuaSgmDestAddrStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 0, 6)
)
ciscoItpXuaSgmDestAddrStateChange.setObjects(
      *(("CISCO-ITP-SP-MIB", "cItpSpCLLICode"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmDisplayName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmAssocId"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmRemoteIpAddr"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmRemoteIpDestState"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaSgmDestAddrStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaSgmDestAddrStateChange.setDescription("The notification is generated when a destination IP address used by SG Mate changes state.")

ciscoItpXuaAspDestAddrStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 0, 7)
)
ciscoItpXuaAspDestAddrStateChange.setObjects(
      *(("CISCO-ITP-SP-MIB", "cItpSpCLLICode"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDisplayName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspAssocIdU32"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspRemoteIpAddr"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspRemoteIpDestState"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspDestAddrStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaAspDestAddrStateChange.setDescription("The notification is generated when a destination IP address used by ASP changes state.")

ciscoItpXuaAspAssocStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 0, 8)
)
ciscoItpXuaAspAssocStateChange.setObjects(
      *(("CISCO-ITP-SP-MIB", "cItpSpCLLICode"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspDisplayName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspAssocIdU32"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspAssocState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaAspAssocFailedReason"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaAspAssocStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaAspAssocStateChange.setDescription("This notification is generated when the association used to connect to the ASP changes state.")

ciscoItpXuaSgmAssocStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 0, 9)
)
ciscoItpXuaSgmAssocStateChange.setObjects(
      *(("CISCO-ITP-SP-MIB", "cItpSpCLLICode"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmDisplayName"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmAssocId"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmAssocState"),
        ("CISCO-ITP-XUA-MIB", "cItpXuaSgmAssocFailedReason"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaSgmAssocStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaSgmAssocStateChange.setDescription("This notification is generated when the association used to connect to the SG Mate changes state.")


# Notifications groups

ciscoItpXuaNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 11)
)
ciscoItpXuaNotificationsGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspStateChange"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmStateChange"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsStateChange"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaNotificationsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaNotificationsGroup.setDescription("M3UA/SUA notifications.")

ciscoItpXuaNotifGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 2, 14)
)
ciscoItpXuaNotifGroupRev1.setObjects(
      *(("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspStateChange"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmStateChange"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsStateChange"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspCongChange"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmCongChange"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaNotifGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaNotifGroupRev1.setDescription("M3UA/SUA notifications.")

ciscoItpXuaNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 3, 5)
)
ciscoItpXuaNotifGroup.setObjects(
      *(("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmDestAddrStateChange"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspDestAddrStateChange"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspAssocStateChange"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmAssocStateChange"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaNotifGroup.setDescription("M3UA/SUA state change notifications.")


# Agent capabilities


# Module compliance

ciscoItpXuaMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 1, 1)
)
ciscoItpXuaMIBCompliance.setObjects(
      *(("CISCO-ITP-XUA-MIB", "ciscoItpXuaScalarsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstLocalIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspRemoteIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspAsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifObjectsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco ITP XUA MIB")

ciscoItpXuaMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 1, 2)
)
ciscoItpXuaMIBComplianceRev1.setObjects(
      *(("CISCO-ITP-XUA-MIB", "ciscoItpXuaScalarsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstLocalIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspRemoteIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspAsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifObjectsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmRemoteIpGroup"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco ITP XUA MIB")

ciscoItpXuaMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 1, 3)
)
ciscoItpXuaMIBComplianceRev2.setObjects(
      *(("CISCO-ITP-XUA-MIB", "ciscoItpXuaScalarsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstLocalIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspRemoteIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspAsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifObjectsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmRemoteIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstGroupRev2"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspGroupRev2"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsGroupRev2"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco ITP XUA MIB")

ciscoItpXuaMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 1, 4)
)
ciscoItpXuaMIBComplianceRev3.setObjects(
      *(("CISCO-ITP-XUA-MIB", "ciscoItpXuaScalarsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstLocalIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspRemoteIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspAsGroupRev3"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifObjectsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmRemoteIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstGroupRev2"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspGroupRev2"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsGroupRev3"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsrGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsrAsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco ITP XUA MIB")

ciscoItpXuaMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 1, 5)
)
ciscoItpXuaMIBComplianceRev4.setObjects(
      *(("CISCO-ITP-XUA-MIB", "ciscoItpXuaScalarsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstLocalIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspRemoteIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspAsGroupRev3"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifObjectsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmRemoteIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstGroupRev2"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspGroupRev2"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsGroupRev3"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsrGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsrAsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmGroupSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmRemoteIpSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspRemoteIpSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaMIBComplianceRev4.setDescription("The compliance statement for entities which implement the Cisco ITP XUA MIB")

ciscoItpXuaMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 1, 6)
)
ciscoItpXuaMIBComplianceRev5.setObjects(
      *(("CISCO-ITP-XUA-MIB", "ciscoItpXuaScalarsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstLocalIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspRemoteIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspAsGroupRev3"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifObjectsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmRemoteIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstGroupRev2"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspGroupRev2"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsGroupRev3"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsrGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsrAsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmGroupSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmRemoteIpSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspRemoteIpSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstGroupSup1Group"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaMIBComplianceRev5.setDescription("The compliance statement for entities which implement the Cisco ITP XUA MIB")

ciscoItpXuaMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 253, 2, 1, 7)
)
ciscoItpXuaMIBComplianceRev6.setObjects(
      *(("CISCO-ITP-XUA-MIB", "ciscoItpXuaScalarsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstLocalIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspRemoteIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspAsGroupRev3"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifObjectsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifGroupRev1"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmRemoteIpGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstGroupRev2"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspGroupRev2"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsGroupRev3"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsrGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsrAsGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmGroupSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaSgmRemoteIpSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspRemoteIpSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaNotifGroup"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaInstGroupSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAsSup1Group"),
        ("CISCO-ITP-XUA-MIB", "ciscoItpXuaAspStatsSup1Group"))
)
if mibBuilder.loadTexts:
    ciscoItpXuaMIBComplianceRev6.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaMIBComplianceRev6.setDescription("The compliance statement for entities which implement the Cisco ITP XUA MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-XUA-MIB",
    **{"CItpXuaProtocol": CItpXuaProtocol,
       "CItpXuaTrafMode": CItpXuaTrafMode,
       "CItpXuaAsState": CItpXuaAsState,
       "CItpXuaAspState": CItpXuaAspState,
       "CItpXuaRouteState": CItpXuaRouteState,
       "CItpXuaAssocState": CItpXuaAssocState,
       "CItpXuaRemoteIpDestState": CItpXuaRemoteIpDestState,
       "ciscoItpXuaMIB": ciscoItpXuaMIB,
       "ciscoItpXuaMIBNotifs": ciscoItpXuaMIBNotifs,
       "ciscoItpXuaAspStateChange": ciscoItpXuaAspStateChange,
       "ciscoItpXuaSgmStateChange": ciscoItpXuaSgmStateChange,
       "ciscoItpXuaAsStateChange": ciscoItpXuaAsStateChange,
       "ciscoItpXuaAspCongChange": ciscoItpXuaAspCongChange,
       "ciscoItpXuaSgmCongChange": ciscoItpXuaSgmCongChange,
       "ciscoItpXuaSgmDestAddrStateChange": ciscoItpXuaSgmDestAddrStateChange,
       "ciscoItpXuaAspDestAddrStateChange": ciscoItpXuaAspDestAddrStateChange,
       "ciscoItpXuaAspAssocStateChange": ciscoItpXuaAspAssocStateChange,
       "ciscoItpXuaSgmAssocStateChange": ciscoItpXuaSgmAssocStateChange,
       "ciscoItpXuaMIBObjects": ciscoItpXuaMIBObjects,
       "cItpXuaScalars": cItpXuaScalars,
       "cItpXuaInstConfigLastChanged": cItpXuaInstConfigLastChanged,
       "cItpXuaSgmConfigLastChanged": cItpXuaSgmConfigLastChanged,
       "cItpXuaAspConfigLastChanged": cItpXuaAspConfigLastChanged,
       "cItpXuaAsConfigLastChanged": cItpXuaAsConfigLastChanged,
       "cItpXuaStateChangeNotifEnabled": cItpXuaStateChangeNotifEnabled,
       "cItpXuaInst": cItpXuaInst,
       "cItpXuaInstTable": cItpXuaInstTable,
       "cItpXuaInstTableEntry": cItpXuaInstTableEntry,
       "cItpXuaInstPort": cItpXuaInstPort,
       "cItpXuaInstProtocol": cItpXuaInstProtocol,
       "cItpXuaInstShut": cItpXuaInstShut,
       "cItpXuaInstActiveASPs": cItpXuaInstActiveASPs,
       "cItpXuaInstRowStatus": cItpXuaInstRowStatus,
       "cItpXuaInstOffload": cItpXuaInstOffload,
       "cItpXuaInstOffloadSlot": cItpXuaInstOffloadSlot,
       "cItpXuaInstOffProcNumber": cItpXuaInstOffProcNumber,
       "cItpXuaInstLocalIp": cItpXuaInstLocalIp,
       "cItpXuaInstLocalIpTable": cItpXuaInstLocalIpTable,
       "cItpXuaInstLocalIpTableEntry": cItpXuaInstLocalIpTableEntry,
       "cItpXuaInstAddrNum": cItpXuaInstAddrNum,
       "cItpXuaInstLocalIpType": cItpXuaInstLocalIpType,
       "cItpXuaInstLocalIpAddr": cItpXuaInstLocalIpAddr,
       "cItpXuaInstLocalIpRowStatus": cItpXuaInstLocalIpRowStatus,
       "cItpXuaSgm": cItpXuaSgm,
       "cItpXuaSgmTable": cItpXuaSgmTable,
       "cItpXuaSgmTableEntry": cItpXuaSgmTableEntry,
       "cItpXuaSgmName": cItpXuaSgmName,
       "cItpXuaSgmAssocId": cItpXuaSgmAssocId,
       "cItpXuaSgmLocalPort": cItpXuaSgmLocalPort,
       "cItpXuaSgmRemotePort": cItpXuaSgmRemotePort,
       "cItpXuaSgmShut": cItpXuaSgmShut,
       "cItpXuaSgmActiveTS": cItpXuaSgmActiveTS,
       "cItpXuaSgmQosClass": cItpXuaSgmQosClass,
       "cItpXuaSgmPassive": cItpXuaSgmPassive,
       "cItpXuaSgmState": cItpXuaSgmState,
       "cItpXuaSgmRowStatus": cItpXuaSgmRowStatus,
       "cItpXuaSgmCongLevel": cItpXuaSgmCongLevel,
       "cItpXuaSgmAssocState": cItpXuaSgmAssocState,
       "cItpXuaSgmAssocFailedReason": cItpXuaSgmAssocFailedReason,
       "cItpXuaAsp": cItpXuaAsp,
       "cItpXuaAspTable": cItpXuaAspTable,
       "cItpXuaAspTableEntry": cItpXuaAspTableEntry,
       "cItpXuaAspName": cItpXuaAspName,
       "cItpXuaAspAssocId": cItpXuaAspAssocId,
       "cItpXuaAspLocalPort": cItpXuaAspLocalPort,
       "cItpXuaAspRemotePort": cItpXuaAspRemotePort,
       "cItpXuaAspProtocol": cItpXuaAspProtocol,
       "cItpXuaAspShut": cItpXuaAspShut,
       "cItpXuaAspBlocked": cItpXuaAspBlocked,
       "cItpXuaAspQosClass": cItpXuaAspQosClass,
       "cItpXuaAspIdentifier": cItpXuaAspIdentifier,
       "cItpXuaAspRowStatus": cItpXuaAspRowStatus,
       "cItpXuaAspCongLevel": cItpXuaAspCongLevel,
       "cItpXuaAspAssocIdU32": cItpXuaAspAssocIdU32,
       "cItpXuaAspAssocState": cItpXuaAspAssocState,
       "cItpXuaAspAssocFailedReason": cItpXuaAspAssocFailedReason,
       "cItpXuaAspRemoteIp": cItpXuaAspRemoteIp,
       "cItpXuaAspRemoteIpTable": cItpXuaAspRemoteIpTable,
       "cItpXuaAspRemoteIpTableEntry": cItpXuaAspRemoteIpTableEntry,
       "cItpXuaAspAddrNum": cItpXuaAspAddrNum,
       "cItpXuaAspRemoteIpType": cItpXuaAspRemoteIpType,
       "cItpXuaAspRemoteIpAddr": cItpXuaAspRemoteIpAddr,
       "cItpXuaAspRemoteIpRowStatus": cItpXuaAspRemoteIpRowStatus,
       "cItpXuaAspRemoteIpDestState": cItpXuaAspRemoteIpDestState,
       "cItpXuaAspStats": cItpXuaAspStats,
       "cItpXuaAspStatsTable": cItpXuaAspStatsTable,
       "cItpXuaAspStatsTableEntry": cItpXuaAspStatsTableEntry,
       "cItpXuaAspPktsFromAsp": cItpXuaAspPktsFromAsp,
       "cItpXuaAspPktsToAsp": cItpXuaAspPktsToAsp,
       "cItpXuaAspPktsFromMtp3": cItpXuaAspPktsFromMtp3,
       "cItpXuaAspPktsToMtp3": cItpXuaAspPktsToMtp3,
       "cItpXuaAspASPUPsRcvd": cItpXuaAspASPUPsRcvd,
       "cItpXuaAspASPUPACKsSent": cItpXuaAspASPUPACKsSent,
       "cItpXuaAspASPDNsRcvd": cItpXuaAspASPDNsRcvd,
       "cItpXuaAspASPDNACKsSent": cItpXuaAspASPDNACKsSent,
       "cItpXuaAspASPACsRcvd": cItpXuaAspASPACsRcvd,
       "cItpXuaAspASPACACKsSent": cItpXuaAspASPACACKsSent,
       "cItpXuaAspASPIAsRcvd": cItpXuaAspASPIAsRcvd,
       "cItpXuaAspASPIAACKsSent": cItpXuaAspASPIAACKsSent,
       "cItpXuaAspErrorsRcvd": cItpXuaAspErrorsRcvd,
       "cItpXuaAspErrorsSent": cItpXuaAspErrorsSent,
       "cItpXuaAspNotifysSent": cItpXuaAspNotifysSent,
       "cItpXuaAspDUNAsRcvd": cItpXuaAspDUNAsRcvd,
       "cItpXuaAspDUNAsSent": cItpXuaAspDUNAsSent,
       "cItpXuaAspDAVAsRcvd": cItpXuaAspDAVAsRcvd,
       "cItpXuaAspDAVAsSent": cItpXuaAspDAVAsSent,
       "cItpXuaAspDUPUsRcvd": cItpXuaAspDUPUsRcvd,
       "cItpXuaAspDUPUsSent": cItpXuaAspDUPUsSent,
       "cItpXuaAspDAUDsRcvd": cItpXuaAspDAUDsRcvd,
       "cItpXuaAspDAUDsSent": cItpXuaAspDAUDsSent,
       "cItpXuaAspSCON0sRcvd": cItpXuaAspSCON0sRcvd,
       "cItpXuaAspSCON1sRcvd": cItpXuaAspSCON1sRcvd,
       "cItpXuaAspSCON2sRcvd": cItpXuaAspSCON2sRcvd,
       "cItpXuaAspSCON3sRcvd": cItpXuaAspSCON3sRcvd,
       "cItpXuaAspSCON0sSent": cItpXuaAspSCON0sSent,
       "cItpXuaAspSCON1sSent": cItpXuaAspSCON1sSent,
       "cItpXuaAspSCON2sSent": cItpXuaAspSCON2sSent,
       "cItpXuaAspSCON3sSent": cItpXuaAspSCON3sSent,
       "cItpXuaAspBytesFromAsp": cItpXuaAspBytesFromAsp,
       "cItpXuaAspBytesToAsp": cItpXuaAspBytesToAsp,
       "cItpXuaAspBytesFromMtp3": cItpXuaAspBytesFromMtp3,
       "cItpXuaAspBytesToMtp3": cItpXuaAspBytesToMtp3,
       "cItpXuaAs": cItpXuaAs,
       "cItpXuaAsTable": cItpXuaAsTable,
       "cItpXuaAsTableEntry": cItpXuaAsTableEntry,
       "cItpXuaAsName": cItpXuaAsName,
       "cItpXuaAsProtocol": cItpXuaAsProtocol,
       "cItpXuaAsShut": cItpXuaAsShut,
       "cItpXuaAsState": cItpXuaAsState,
       "cItpXuaAsStateOnSgMate": cItpXuaAsStateOnSgMate,
       "cItpXuaAsActiveTS": cItpXuaAsActiveTS,
       "cItpXuaAsQosClass": cItpXuaAsQosClass,
       "cItpXuaAsTrafMode": cItpXuaAsTrafMode,
       "cItpXuaAsRerouting": cItpXuaAsRerouting,
       "cItpXuaAsRoutingContext": cItpXuaAsRoutingContext,
       "cItpXuaAsRkParameters": cItpXuaAsRkParameters,
       "cItpXuaAsRkDpc": cItpXuaAsRkDpc,
       "cItpXuaAsRkOpc": cItpXuaAsRkOpc,
       "cItpXuaAsRkOpcMask": cItpXuaAsRkOpcMask,
       "cItpXuaAsRkSi": cItpXuaAsRkSi,
       "cItpXuaAsRkSsn": cItpXuaAsRkSsn,
       "cItpXuaAsRkGtt": cItpXuaAsRkGtt,
       "cItpXuaAsRkCicMin": cItpXuaAsRkCicMin,
       "cItpXuaAsRkCicMax": cItpXuaAsRkCicMax,
       "cItpXuaAsPktsFromMtp3": cItpXuaAsPktsFromMtp3,
       "cItpXuaAsPktsToASPsOfAs": cItpXuaAsPktsToASPsOfAs,
       "cItpXuaAsRowStatus": cItpXuaAsRowStatus,
       "cItpXuaAsNetworkName": cItpXuaAsNetworkName,
       "cItpXuaAsNetworkAppear": cItpXuaAsNetworkAppear,
       "cItpXuaAsCongLevel": cItpXuaAsCongLevel,
       "cItpXuaAsPktsToMtp3": cItpXuaAsPktsToMtp3,
       "cItpXuaAsPktsFromASPsOfAs": cItpXuaAsPktsFromASPsOfAs,
       "cItpXuaAsBytesFromMtp3": cItpXuaAsBytesFromMtp3,
       "cItpXuaAsBytesToASPsOfAs": cItpXuaAsBytesToASPsOfAs,
       "cItpXuaAsBytesToMtp3": cItpXuaAsBytesToMtp3,
       "cItpXuaAsBytesFromASPsOfAs": cItpXuaAsBytesFromASPsOfAs,
       "cItpXuaAspAs": cItpXuaAspAs,
       "cItpXuaAspAsTable": cItpXuaAspAsTable,
       "cItpXuaAspAsTableEntry": cItpXuaAspAsTableEntry,
       "cItpXuaAspAsName": cItpXuaAspAsName,
       "cItpXuaAspAsState": cItpXuaAspAsState,
       "cItpXuaAspAsActiveTS": cItpXuaAspAsActiveTS,
       "cItpXuaAspAsRowStatus": cItpXuaAspAsRowStatus,
       "cItpXuaAspAsWeight": cItpXuaAspAsWeight,
       "cItpXuaMIBNotifObjects": cItpXuaMIBNotifObjects,
       "cItpXuaSgmDisplayName": cItpXuaSgmDisplayName,
       "cItpXuaAspDisplayName": cItpXuaAspDisplayName,
       "cItpXuaAsDisplayName": cItpXuaAsDisplayName,
       "cItpXuaSgmRemoteIp": cItpXuaSgmRemoteIp,
       "cItpXuaSgmRemoteIpTable": cItpXuaSgmRemoteIpTable,
       "cItpXuaSgmRemoteIpTableEntry": cItpXuaSgmRemoteIpTableEntry,
       "cItpXuaSgmAddrNum": cItpXuaSgmAddrNum,
       "cItpXuaSgmRemoteIpType": cItpXuaSgmRemoteIpType,
       "cItpXuaSgmRemoteIpAddr": cItpXuaSgmRemoteIpAddr,
       "cItpXuaSgmRemoteIpRowStatus": cItpXuaSgmRemoteIpRowStatus,
       "cItpXuaSgmRemoteIpDestState": cItpXuaSgmRemoteIpDestState,
       "cItpXuaASRoute": cItpXuaASRoute,
       "cItpXuaASRouteTable": cItpXuaASRouteTable,
       "cItpXuaASRouteTableEntry": cItpXuaASRouteTableEntry,
       "cItpXuaAsrName": cItpXuaAsrName,
       "cItpXuaAsrNetwork": cItpXuaAsrNetwork,
       "cItpXuaAsrProtocol": cItpXuaAsrProtocol,
       "cItpXuaAsrRoutingContext": cItpXuaAsrRoutingContext,
       "cItpXuaAsrDpc": cItpXuaAsrDpc,
       "cItpXuaAsrShut": cItpXuaAsrShut,
       "cItpXuaAsrSgmateState": cItpXuaAsrSgmateState,
       "cItpXuaAsrSgmatePriority": cItpXuaAsrSgmatePriority,
       "cItpXuaAsrOutbPktsRcvd": cItpXuaAsrOutbPktsRcvd,
       "cItpXuaAsrOutbByteRcvd": cItpXuaAsrOutbByteRcvd,
       "cItpXuaAsrOutbPktsSent": cItpXuaAsrOutbPktsSent,
       "cItpXuaAsrOutbByteSent": cItpXuaAsrOutbByteSent,
       "cItpXuaAsrSgmateDunaRcvd": cItpXuaAsrSgmateDunaRcvd,
       "cItpXuaAsrSgmateDavaRcvd": cItpXuaAsrSgmateDavaRcvd,
       "cItpXuaAsrSgmateDrstRcvd": cItpXuaAsrSgmateDrstRcvd,
       "cItpXuaAsrRowStatus": cItpXuaAsrRowStatus,
       "cItpXuaASRouteAs": cItpXuaASRouteAs,
       "cItpXuaASRouteAsTable": cItpXuaASRouteAsTable,
       "cItpXuaASRouteAsTableEntry": cItpXuaASRouteAsTableEntry,
       "cItpXuaAsrAsName": cItpXuaAsrAsName,
       "cItpXuaAsrAsPriority": cItpXuaAsrAsPriority,
       "cItpXuaAsrAsState": cItpXuaAsrAsState,
       "cItpXuaAsrAsOutbPktsRcvd": cItpXuaAsrAsOutbPktsRcvd,
       "cItpXuaAsrAsOutbByteRcvd": cItpXuaAsrAsOutbByteRcvd,
       "cItpXuaAsrAsOutbPktsSent": cItpXuaAsrAsOutbPktsSent,
       "cItpXuaAsrAsOutbByteSent": cItpXuaAsrAsOutbByteSent,
       "cItpXuaAsrAsDunaRcvd": cItpXuaAsrAsDunaRcvd,
       "cItpXuaAsrAsDavaRcvd": cItpXuaAsrAsDavaRcvd,
       "cItpXuaAsrAsDrstRcvd": cItpXuaAsrAsDrstRcvd,
       "cItpXuaAsrAsRowStatus": cItpXuaAsrAsRowStatus,
       "ciscoItpXuaConformance": ciscoItpXuaConformance,
       "ciscoItpXuaMIBCompliances": ciscoItpXuaMIBCompliances,
       "ciscoItpXuaMIBCompliance": ciscoItpXuaMIBCompliance,
       "ciscoItpXuaMIBComplianceRev1": ciscoItpXuaMIBComplianceRev1,
       "ciscoItpXuaMIBComplianceRev2": ciscoItpXuaMIBComplianceRev2,
       "ciscoItpXuaMIBComplianceRev3": ciscoItpXuaMIBComplianceRev3,
       "ciscoItpXuaMIBComplianceRev4": ciscoItpXuaMIBComplianceRev4,
       "ciscoItpXuaMIBComplianceRev5": ciscoItpXuaMIBComplianceRev5,
       "ciscoItpXuaMIBComplianceRev6": ciscoItpXuaMIBComplianceRev6,
       "ciscoItpXuaMIBGroups": ciscoItpXuaMIBGroups,
       "ciscoItpXuaScalarsGroup": ciscoItpXuaScalarsGroup,
       "ciscoItpXuaInstGroup": ciscoItpXuaInstGroup,
       "ciscoItpXuaInstLocalIpGroup": ciscoItpXuaInstLocalIpGroup,
       "ciscoItpXuaSgmGroup": ciscoItpXuaSgmGroup,
       "ciscoItpXuaAspGroup": ciscoItpXuaAspGroup,
       "ciscoItpXuaAspRemoteIpGroup": ciscoItpXuaAspRemoteIpGroup,
       "ciscoItpXuaAspStatsGroup": ciscoItpXuaAspStatsGroup,
       "ciscoItpXuaAsGroup": ciscoItpXuaAsGroup,
       "ciscoItpXuaAspAsGroup": ciscoItpXuaAspAsGroup,
       "ciscoItpXuaNotifObjectsGroup": ciscoItpXuaNotifObjectsGroup,
       "ciscoItpXuaNotificationsGroup": ciscoItpXuaNotificationsGroup,
       "ciscoItpXuaSgmGroupRev1": ciscoItpXuaSgmGroupRev1,
       "ciscoItpXuaAspGroupRev1": ciscoItpXuaAspGroupRev1,
       "ciscoItpXuaNotifGroupRev1": ciscoItpXuaNotifGroupRev1,
       "ciscoItpXuaSgmRemoteIpGroup": ciscoItpXuaSgmRemoteIpGroup,
       "ciscoItpXuaInstGroupRev2": ciscoItpXuaInstGroupRev2,
       "ciscoItpXuaAspGroupRev2": ciscoItpXuaAspGroupRev2,
       "ciscoItpXuaAsGroupRev2": ciscoItpXuaAsGroupRev2,
       "ciscoItpXuaAsGroupRev3": ciscoItpXuaAsGroupRev3,
       "ciscoItpXuaAspAsGroupRev3": ciscoItpXuaAspAsGroupRev3,
       "ciscoItpXuaAsrGroup": ciscoItpXuaAsrGroup,
       "ciscoItpXuaAsrAsGroup": ciscoItpXuaAsrAsGroup,
       "ciscoItpXuaSup1Groups": ciscoItpXuaSup1Groups,
       "ciscoItpXuaSgmGroupSup1Group": ciscoItpXuaSgmGroupSup1Group,
       "ciscoItpXuaSgmRemoteIpSup1Group": ciscoItpXuaSgmRemoteIpSup1Group,
       "ciscoItpXuaAspSup1Group": ciscoItpXuaAspSup1Group,
       "ciscoItpXuaAspRemoteIpSup1Group": ciscoItpXuaAspRemoteIpSup1Group,
       "ciscoItpXuaNotifGroup": ciscoItpXuaNotifGroup,
       "ciscoItpXuaInstGroupSup1Group": ciscoItpXuaInstGroupSup1Group,
       "ciscoItpXuaAsSup1Group": ciscoItpXuaAsSup1Group,
       "ciscoItpXuaAspStatsSup1Group": ciscoItpXuaAspStatsSup1Group}
)
