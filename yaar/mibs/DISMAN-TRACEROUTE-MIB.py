# SNMP MIB module (DISMAN-TRACEROUTE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DISMAN-TRACEROUTE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:24:35 2026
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

(OperationResponseStatus,) = mibBuilder.importSymbols(
    "DISMAN-PING-MIB",
    "OperationResponseStatus")

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

traceRouteMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 81)
)
if mibBuilder.loadTexts:
    traceRouteMIB.setRevisions(
        ("2006-06-13 00:00",
         "2000-09-21 00:00")
    )
if mibBuilder.loadTexts:
    traceRouteMIB.setLastUpdated("200606130000Z")
if mibBuilder.loadTexts:
    traceRouteMIB.setOrganization("IETF Distributed Management Working Group")
if mibBuilder.loadTexts:
    traceRouteMIB.setContactInfo("Juergen Quittek NEC Europe Ltd. Network Laboratories Kurfuersten-Anlage 36 69115 Heidelberg Germany Phone: +49 6221 4342-115 Email: quittek@netlab.nec.de")
if mibBuilder.loadTexts:
    traceRouteMIB.setDescription("The Traceroute MIB (DISMAN-TRACEROUTE-MIB) provides access to the traceroute capability at a remote host. Copyright (C) The Internet Society (2006). This version of this MIB module is part of RFC 4560; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_TraceRouteNotifications_ObjectIdentity = ObjectIdentity
traceRouteNotifications = _TraceRouteNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 81, 0)
)
_TraceRouteObjects_ObjectIdentity = ObjectIdentity
traceRouteObjects = _TraceRouteObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 81, 1)
)


class _TraceRouteMaxConcurrentRequests_Type(Unsigned32):
    """Custom type traceRouteMaxConcurrentRequests based on Unsigned32"""
    defaultValue = 10


_TraceRouteMaxConcurrentRequests_Type.__name__ = "Unsigned32"
_TraceRouteMaxConcurrentRequests_Object = MibScalar
traceRouteMaxConcurrentRequests = _TraceRouteMaxConcurrentRequests_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 1),
    _TraceRouteMaxConcurrentRequests_Type()
)
traceRouteMaxConcurrentRequests.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    traceRouteMaxConcurrentRequests.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteMaxConcurrentRequests.setUnits("requests")
if mibBuilder.loadTexts:
    traceRouteMaxConcurrentRequests.setDescription("The maximum number of concurrent active traceroute requests that are allowed within an agent implementation. A value of 0 for this object implies that there is no limit for the number of concurrent active requests in effect. The limit applies only to new requests being activated. When a new value is set, the agent will continue processing all the requests already active, even if their number exceeds the limit just imposed.")
_TraceRouteCtlTable_Object = MibTable
traceRouteCtlTable = _TraceRouteCtlTable_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2)
)
if mibBuilder.loadTexts:
    traceRouteCtlTable.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlTable.setDescription("Defines the Remote Operations Traceroute Control Table for providing the capability of invoking traceroute from a remote host. The results of traceroute operations can be stored in the traceRouteResultsTable, traceRouteProbeHistoryTable, and the traceRouteHopsTable.")
_TraceRouteCtlEntry_Object = MibTableRow
traceRouteCtlEntry = _TraceRouteCtlEntry_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1)
)
traceRouteCtlEntry.setIndexNames(
    (0, "DISMAN-TRACEROUTE-MIB", "traceRouteCtlOwnerIndex"),
    (0, "DISMAN-TRACEROUTE-MIB", "traceRouteCtlTestName"),
)
if mibBuilder.loadTexts:
    traceRouteCtlEntry.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlEntry.setDescription("Defines an entry in the traceRouteCtlTable. The first index element, traceRouteCtlOwnerIndex, is of type SnmpAdminString, a textual convention that allows for use of the SNMPv3 View-Based Access Control Model (RFC 3415, VACM) and that allows a management application to identify its entries. The second index, traceRouteCtlTestName (also an SnmpAdminString), enables the same management application to have multiple requests outstanding.")


class _TraceRouteCtlOwnerIndex_Type(SnmpAdminString):
    """Custom type traceRouteCtlOwnerIndex based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_TraceRouteCtlOwnerIndex_Type.__name__ = "SnmpAdminString"
_TraceRouteCtlOwnerIndex_Object = MibTableColumn
traceRouteCtlOwnerIndex = _TraceRouteCtlOwnerIndex_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 1),
    _TraceRouteCtlOwnerIndex_Type()
)
traceRouteCtlOwnerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    traceRouteCtlOwnerIndex.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlOwnerIndex.setDescription("To facilitate the provisioning of access control by a security administrator using the View-Based Access Control Model (RFC 3415, VACM) for tables in which multiple users may need to create or modify entries independently, the initial index is used as an 'owner index'. Such an initial index has a syntax of SnmpAdminString and can thus be trivially mapped to a securityName or groupName defined in VACM, in accordance with a security policy. When used in conjunction with such a security policy, all entries in the table belonging to a particular user (or group) will have the same value for this initial index. For a given user's entries in a particular table, the object identifiers for the information in these entries will have the same subidentifiers (except for the 'column' subidentifier) up to the end of the encoded owner index. To configure VACM to permit access to this portion of the table, one would create vacmViewTreeFamilyTable entries with the value of vacmViewTreeFamilySubtree including the owner index portion, and vacmViewTreeFamilyMask 'wildcarding' the column subidentifier. More elaborate configurations are possible.")


class _TraceRouteCtlTestName_Type(SnmpAdminString):
    """Custom type traceRouteCtlTestName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_TraceRouteCtlTestName_Type.__name__ = "SnmpAdminString"
_TraceRouteCtlTestName_Object = MibTableColumn
traceRouteCtlTestName = _TraceRouteCtlTestName_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 2),
    _TraceRouteCtlTestName_Type()
)
traceRouteCtlTestName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    traceRouteCtlTestName.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlTestName.setDescription("The name of a traceroute test. This is locally unique, within the scope of a traceRouteCtlOwnerIndex.")


class _TraceRouteCtlTargetAddressType_Type(InetAddressType):
    """Custom type traceRouteCtlTargetAddressType based on InetAddressType"""
    defaultValue = 0


_TraceRouteCtlTargetAddressType_Type.__name__ = "InetAddressType"
_TraceRouteCtlTargetAddressType_Object = MibTableColumn
traceRouteCtlTargetAddressType = _TraceRouteCtlTargetAddressType_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 3),
    _TraceRouteCtlTargetAddressType_Type()
)
traceRouteCtlTargetAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlTargetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlTargetAddressType.setDescription("Specifies the type of host address to be used on the traceroute request at the remote host.")
_TraceRouteCtlTargetAddress_Type = InetAddress
_TraceRouteCtlTargetAddress_Object = MibTableColumn
traceRouteCtlTargetAddress = _TraceRouteCtlTargetAddress_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 4),
    _TraceRouteCtlTargetAddress_Type()
)
traceRouteCtlTargetAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlTargetAddress.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlTargetAddress.setDescription("Specifies the host address used on the traceroute request at the remote host. The host address type can be determined by examining the value of the corresponding traceRouteCtlTargetAddressType. A value for this object MUST be set prior to transitioning its corresponding traceRouteCtlEntry to active(1) via traceRouteCtlRowStatus.")


class _TraceRouteCtlByPassRouteTable_Type(TruthValue):
    """Custom type traceRouteCtlByPassRouteTable based on TruthValue"""
    defaultValue = 2


_TraceRouteCtlByPassRouteTable_Type.__name__ = "TruthValue"
_TraceRouteCtlByPassRouteTable_Object = MibTableColumn
traceRouteCtlByPassRouteTable = _TraceRouteCtlByPassRouteTable_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 5),
    _TraceRouteCtlByPassRouteTable_Type()
)
traceRouteCtlByPassRouteTable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlByPassRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlByPassRouteTable.setDescription("The purpose of this object is to enable optional bypassing the route table. If enabled, the remote host will bypass the normal routing tables and send directly to a host on an attached network. If the host is not on a directly attached network, an error is returned. This option can be used to perform the traceroute operation to a local host through an interface that has no route defined (e.g., after the interface was dropped by the routing daemon at the host).")


class _TraceRouteCtlDataSize_Type(Unsigned32):
    """Custom type traceRouteCtlDataSize based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65507),
    )


_TraceRouteCtlDataSize_Type.__name__ = "Unsigned32"
_TraceRouteCtlDataSize_Object = MibTableColumn
traceRouteCtlDataSize = _TraceRouteCtlDataSize_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 6),
    _TraceRouteCtlDataSize_Type()
)
traceRouteCtlDataSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlDataSize.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlDataSize.setUnits("octets")
if mibBuilder.loadTexts:
    traceRouteCtlDataSize.setDescription("Specifies the size of the data portion of a traceroute request, in octets. If the RECOMMENDED traceroute method (UDP datagrams as probes) is used, then the value contained in this object MUST be applied. If another traceroute method is used for which the specified size is not appropriate, then the implementation SHOULD use whatever size (appropriate to the method) is closest to the specified size. The maximum value for this object was computed by subtracting the smallest possible IP header size of 20 octets (IPv4 header with no options) and the UDP header size of 8 octets from the maximum IP packet size. An IP packet has a maximum size of 65535 octets (excluding IPv6 Jumbograms).")


class _TraceRouteCtlTimeOut_Type(Unsigned32):
    """Custom type traceRouteCtlTimeOut based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_TraceRouteCtlTimeOut_Type.__name__ = "Unsigned32"
_TraceRouteCtlTimeOut_Object = MibTableColumn
traceRouteCtlTimeOut = _TraceRouteCtlTimeOut_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 7),
    _TraceRouteCtlTimeOut_Type()
)
traceRouteCtlTimeOut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlTimeOut.setUnits("seconds")
if mibBuilder.loadTexts:
    traceRouteCtlTimeOut.setDescription("Specifies the time-out value, in seconds, for a traceroute request.")


class _TraceRouteCtlProbesPerHop_Type(Unsigned32):
    """Custom type traceRouteCtlProbesPerHop based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_TraceRouteCtlProbesPerHop_Type.__name__ = "Unsigned32"
_TraceRouteCtlProbesPerHop_Object = MibTableColumn
traceRouteCtlProbesPerHop = _TraceRouteCtlProbesPerHop_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 8),
    _TraceRouteCtlProbesPerHop_Type()
)
traceRouteCtlProbesPerHop.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlProbesPerHop.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlProbesPerHop.setUnits("probes")
if mibBuilder.loadTexts:
    traceRouteCtlProbesPerHop.setDescription("Specifies the number of times to reissue a traceroute request with the same time-to-live (TTL) value.")


class _TraceRouteCtlPort_Type(Unsigned32):
    """Custom type traceRouteCtlPort based on Unsigned32"""
    defaultValue = 33434

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_TraceRouteCtlPort_Type.__name__ = "Unsigned32"
_TraceRouteCtlPort_Object = MibTableColumn
traceRouteCtlPort = _TraceRouteCtlPort_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 9),
    _TraceRouteCtlPort_Type()
)
traceRouteCtlPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlPort.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlPort.setUnits("UDP Port")
if mibBuilder.loadTexts:
    traceRouteCtlPort.setDescription("Specifies the (initial) UDP port to send the traceroute request to. A port needs to be specified that is not in use at the destination (target) host. The default value for this object is the IANA assigned port, 33434, for the traceroute function.")


class _TraceRouteCtlMaxTtl_Type(Unsigned32):
    """Custom type traceRouteCtlMaxTtl based on Unsigned32"""
    defaultValue = 30

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_TraceRouteCtlMaxTtl_Type.__name__ = "Unsigned32"
_TraceRouteCtlMaxTtl_Object = MibTableColumn
traceRouteCtlMaxTtl = _TraceRouteCtlMaxTtl_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 10),
    _TraceRouteCtlMaxTtl_Type()
)
traceRouteCtlMaxTtl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlMaxTtl.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlMaxTtl.setUnits("time-to-live value")
if mibBuilder.loadTexts:
    traceRouteCtlMaxTtl.setDescription("Specifies the maximum time-to-live value.")


class _TraceRouteCtlDSField_Type(Unsigned32):
    """Custom type traceRouteCtlDSField based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_TraceRouteCtlDSField_Type.__name__ = "Unsigned32"
_TraceRouteCtlDSField_Object = MibTableColumn
traceRouteCtlDSField = _TraceRouteCtlDSField_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 11),
    _TraceRouteCtlDSField_Type()
)
traceRouteCtlDSField.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlDSField.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlDSField.setReference("Refer to RFC 1812 for the definition of the IPv4 TOS octet and to RFC 2460 for the definition of the IPv6 Traffic Class octet. Refer to RFC 2474 and RFC 3260 for the definition of the Differentiated Services Field.")
if mibBuilder.loadTexts:
    traceRouteCtlDSField.setDescription("Specifies the value to store in the Type of Service (TOS) octet in the IPv4 header or in the Traffic Class octet in the IPv6 header, respectively, of the IP packet used to encapsulate the traceroute probe. The octet to be set in the IP header contains the Differentiated Services (DS) Field in the six most significant bits. This option can be used to determine what effect an explicit DS Field setting has on a traceroute response. Not all values are legal or meaningful. A value of 0 means that the function represented by this option is not supported. DS Field usage is often not supported by IP implementations, and not all values are supported. Refer to RFC 2474 and RFC 3260 for guidance on usage of this field.")


class _TraceRouteCtlSourceAddressType_Type(InetAddressType):
    """Custom type traceRouteCtlSourceAddressType based on InetAddressType"""
    defaultValue = 0


_TraceRouteCtlSourceAddressType_Type.__name__ = "InetAddressType"
_TraceRouteCtlSourceAddressType_Object = MibTableColumn
traceRouteCtlSourceAddressType = _TraceRouteCtlSourceAddressType_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 12),
    _TraceRouteCtlSourceAddressType_Type()
)
traceRouteCtlSourceAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlSourceAddressType.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlSourceAddressType.setDescription("Specifies the type of the source address, traceRouteCtlSourceAddress, to be used at a remote host when a traceroute operation is performed.")


class _TraceRouteCtlSourceAddress_Type(InetAddress):
    """Custom type traceRouteCtlSourceAddress based on InetAddress"""
    defaultHexValue = ""


_TraceRouteCtlSourceAddress_Type.__name__ = "InetAddress"
_TraceRouteCtlSourceAddress_Object = MibTableColumn
traceRouteCtlSourceAddress = _TraceRouteCtlSourceAddress_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 13),
    _TraceRouteCtlSourceAddress_Type()
)
traceRouteCtlSourceAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlSourceAddress.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlSourceAddress.setDescription("Use the specified IP address (which must be given as an IP number, not a hostname) as the source address in outgoing probe packets. On hosts with more than one IP address, this option can be used to select the address to be used. If the IP address is not one of this machine's interface addresses, an error is returned, and nothing is sent. A zero-length octet string value for this object disables source address specification. The address type (InetAddressType) that relates to this object is specified by the corresponding value of traceRouteCtlSourceAddressType.")


class _TraceRouteCtlIfIndex_Type(InterfaceIndexOrZero):
    """Custom type traceRouteCtlIfIndex based on InterfaceIndexOrZero"""
    defaultValue = 0


_TraceRouteCtlIfIndex_Type.__name__ = "InterfaceIndexOrZero"
_TraceRouteCtlIfIndex_Object = MibTableColumn
traceRouteCtlIfIndex = _TraceRouteCtlIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 14),
    _TraceRouteCtlIfIndex_Type()
)
traceRouteCtlIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlIfIndex.setDescription("Setting this object to an interface's ifIndex prior to starting a remote traceroute operation directs the traceroute probes to be transmitted over the specified interface. A value of zero for this object implies that this option is not enabled.")


class _TraceRouteCtlMiscOptions_Type(SnmpAdminString):
    """Custom type traceRouteCtlMiscOptions based on SnmpAdminString"""
    defaultHexValue = ""


_TraceRouteCtlMiscOptions_Type.__name__ = "SnmpAdminString"
_TraceRouteCtlMiscOptions_Object = MibTableColumn
traceRouteCtlMiscOptions = _TraceRouteCtlMiscOptions_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 15),
    _TraceRouteCtlMiscOptions_Type()
)
traceRouteCtlMiscOptions.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlMiscOptions.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlMiscOptions.setDescription("Enables an application to specify implementation-dependent options.")


class _TraceRouteCtlMaxFailures_Type(Unsigned32):
    """Custom type traceRouteCtlMaxFailures based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_TraceRouteCtlMaxFailures_Type.__name__ = "Unsigned32"
_TraceRouteCtlMaxFailures_Object = MibTableColumn
traceRouteCtlMaxFailures = _TraceRouteCtlMaxFailures_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 16),
    _TraceRouteCtlMaxFailures_Type()
)
traceRouteCtlMaxFailures.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlMaxFailures.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlMaxFailures.setUnits("timeouts")
if mibBuilder.loadTexts:
    traceRouteCtlMaxFailures.setDescription("The value of this object indicates the maximum number of consecutive timeouts allowed before a remote traceroute request is terminated. A value of either 255 (maximum hop count/possible TTL value) or 0 indicates that the function of terminating a remote traceroute request when a specific number of consecutive timeouts are detected is disabled.")


class _TraceRouteCtlDontFragment_Type(TruthValue):
    """Custom type traceRouteCtlDontFragment based on TruthValue"""
    defaultValue = 2


_TraceRouteCtlDontFragment_Type.__name__ = "TruthValue"
_TraceRouteCtlDontFragment_Object = MibTableColumn
traceRouteCtlDontFragment = _TraceRouteCtlDontFragment_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 17),
    _TraceRouteCtlDontFragment_Type()
)
traceRouteCtlDontFragment.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlDontFragment.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlDontFragment.setDescription("This object enables setting of the don't fragment flag (DF) in the IP header for a probe. Use of this object enables a manual PATH MTU test is performed.")


class _TraceRouteCtlInitialTtl_Type(Unsigned32):
    """Custom type traceRouteCtlInitialTtl based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_TraceRouteCtlInitialTtl_Type.__name__ = "Unsigned32"
_TraceRouteCtlInitialTtl_Object = MibTableColumn
traceRouteCtlInitialTtl = _TraceRouteCtlInitialTtl_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 18),
    _TraceRouteCtlInitialTtl_Type()
)
traceRouteCtlInitialTtl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlInitialTtl.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlInitialTtl.setDescription("The value of this object specifies the initial TTL value to use. This enables bypassing the initial (often well known) portion of a path.")


class _TraceRouteCtlFrequency_Type(Unsigned32):
    """Custom type traceRouteCtlFrequency based on Unsigned32"""
    defaultValue = 0


_TraceRouteCtlFrequency_Type.__name__ = "Unsigned32"
_TraceRouteCtlFrequency_Object = MibTableColumn
traceRouteCtlFrequency = _TraceRouteCtlFrequency_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 19),
    _TraceRouteCtlFrequency_Type()
)
traceRouteCtlFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlFrequency.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlFrequency.setUnits("seconds")
if mibBuilder.loadTexts:
    traceRouteCtlFrequency.setDescription("The number of seconds to wait before repeating a traceroute test, as defined by the value of the various objects in the corresponding row. After a single test is completed the number of seconds as defined by the value of traceRouteCtlFrequency MUST elapse before the next traceroute test is started. A value of 0 for this object implies that the test as defined by the corresponding entry will not be repeated.")


class _TraceRouteCtlStorageType_Type(StorageType):
    """Custom type traceRouteCtlStorageType based on StorageType"""
    defaultValue = 3


_TraceRouteCtlStorageType_Type.__name__ = "StorageType"
_TraceRouteCtlStorageType_Object = MibTableColumn
traceRouteCtlStorageType = _TraceRouteCtlStorageType_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 20),
    _TraceRouteCtlStorageType_Type()
)
traceRouteCtlStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlStorageType.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")


class _TraceRouteCtlAdminStatus_Type(Integer32):
    """Custom type traceRouteCtlAdminStatus based on Integer32"""
    defaultValue = 2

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


_TraceRouteCtlAdminStatus_Type.__name__ = "Integer32"
_TraceRouteCtlAdminStatus_Object = MibTableColumn
traceRouteCtlAdminStatus = _TraceRouteCtlAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 21),
    _TraceRouteCtlAdminStatus_Type()
)
traceRouteCtlAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlAdminStatus.setDescription("Reflects the desired state that an traceRouteCtlEntry should be in: enabled(1) - Attempt to activate the test as defined by this traceRouteCtlEntry. disabled(2) - Deactivate the test as defined by this traceRouteCtlEntry. Refer to the corresponding traceRouteResultsOperStatus to determine the operational state of the test defined by this entry.")


class _TraceRouteCtlDescr_Type(SnmpAdminString):
    """Custom type traceRouteCtlDescr based on SnmpAdminString"""
    defaultHexValue = ""


_TraceRouteCtlDescr_Type.__name__ = "SnmpAdminString"
_TraceRouteCtlDescr_Object = MibTableColumn
traceRouteCtlDescr = _TraceRouteCtlDescr_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 22),
    _TraceRouteCtlDescr_Type()
)
traceRouteCtlDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlDescr.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlDescr.setDescription("The purpose of this object is to provide a descriptive name of the remote traceroute test.")


class _TraceRouteCtlMaxRows_Type(Unsigned32):
    """Custom type traceRouteCtlMaxRows based on Unsigned32"""
    defaultValue = 50


_TraceRouteCtlMaxRows_Type.__name__ = "Unsigned32"
_TraceRouteCtlMaxRows_Object = MibTableColumn
traceRouteCtlMaxRows = _TraceRouteCtlMaxRows_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 23),
    _TraceRouteCtlMaxRows_Type()
)
traceRouteCtlMaxRows.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlMaxRows.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlMaxRows.setUnits("rows")
if mibBuilder.loadTexts:
    traceRouteCtlMaxRows.setDescription("The maximum number of corresponding entries allowed in the traceRouteProbeHistoryTable. An implementation of this MIB will remove the oldest corresponding entry in the traceRouteProbeHistoryTable to allow the addition of an new entry once the number of corresponding rows in the traceRouteProbeHistoryTable reaches this value. Old entries are not removed when a new test is started. Entries are added to the traceRouteProbeHistoryTable until traceRouteCtlMaxRows is reached before entries begin to be removed. A value of 0 for this object disables creation of traceRouteProbeHistoryTable entries.")


class _TraceRouteCtlTrapGeneration_Type(Bits):
    """Custom type traceRouteCtlTrapGeneration based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("pathChange", 0),
          ("testFailure", 1),
          ("testCompletion", 2))
    )

_TraceRouteCtlTrapGeneration_Type.__name__ = "Bits"
_TraceRouteCtlTrapGeneration_Object = MibTableColumn
traceRouteCtlTrapGeneration = _TraceRouteCtlTrapGeneration_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 24),
    _TraceRouteCtlTrapGeneration_Type()
)
traceRouteCtlTrapGeneration.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlTrapGeneration.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlTrapGeneration.setDescription("The value of this object determines when and whether to generate a notification for this entry: pathChange(0) - Generate a traceRoutePathChange notification when the current path varies from a previously determined path. testFailure(1) - Generate a traceRouteTestFailed notification when the full path to a target can't be determined. testCompletion(2) - Generate a traceRouteTestCompleted notification when the path to a target has been determined. The value of this object defaults to an empty set, indicating that none of the above options has been selected.")


class _TraceRouteCtlCreateHopsEntries_Type(TruthValue):
    """Custom type traceRouteCtlCreateHopsEntries based on TruthValue"""
    defaultValue = 2


_TraceRouteCtlCreateHopsEntries_Type.__name__ = "TruthValue"
_TraceRouteCtlCreateHopsEntries_Object = MibTableColumn
traceRouteCtlCreateHopsEntries = _TraceRouteCtlCreateHopsEntries_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 25),
    _TraceRouteCtlCreateHopsEntries_Type()
)
traceRouteCtlCreateHopsEntries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlCreateHopsEntries.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlCreateHopsEntries.setDescription("The current path for a traceroute test is kept in the traceRouteHopsTable on a per-hop basis when the value of this object is true(1).")


class _TraceRouteCtlType_Type(ObjectIdentifier):
    """Custom type traceRouteCtlType based on ObjectIdentifier"""
    defaultValue = (1, 3, 6, 1, 2, 1, 81, 3, 1)


_TraceRouteCtlType_Type.__name__ = "ObjectIdentifier"
_TraceRouteCtlType_Object = MibTableColumn
traceRouteCtlType = _TraceRouteCtlType_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 26),
    _TraceRouteCtlType_Type()
)
traceRouteCtlType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlType.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlType.setDescription("The value of this object is used either to report or to select the implementation method to be used for performing a traceroute operation. The value of this object may be selected from traceRouteImplementationTypeDomains. Additional implementation types should be allocated as required by implementers of the DISMAN-TRACEROUTE-MIB under their enterprise specific registration point, not beneath traceRouteImplementationTypeDomains.")
_TraceRouteCtlRowStatus_Type = RowStatus
_TraceRouteCtlRowStatus_Object = MibTableColumn
traceRouteCtlRowStatus = _TraceRouteCtlRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 2, 1, 27),
    _TraceRouteCtlRowStatus_Type()
)
traceRouteCtlRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    traceRouteCtlRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlRowStatus.setReference("See definition of RowStatus in RFC 2579, 'Textual Conventions for SMIv2.'")
if mibBuilder.loadTexts:
    traceRouteCtlRowStatus.setDescription("This object allows entries to be created and deleted in the traceRouteCtlTable. Deletion of an entry in this table results in a deletion of all corresponding (same traceRouteCtlOwnerIndex and traceRouteCtlTestName index values) traceRouteResultsTable, traceRouteProbeHistoryTable, and traceRouteHopsTable entries. A value MUST be specified for traceRouteCtlTargetAddress prior to acceptance of a transition to active(1) state. When a value for pingCtlTargetAddress is set, the value of object pingCtlRowStatus changes from notReady(3) to notInService(2). Activation of a remote traceroute operation is controlled via traceRouteCtlAdminStatus, and not by transitioning of this object's value to active(1). Transitions in and out of active(1) state are not allowed while an entry's traceRouteResultsOperStatus is active(1), with the exception that deletion of an entry in this table by setting its RowStatus object to destroy(6) will stop an active traceroute operation. The operational state of an traceroute operation can be determined by examination of the corresponding traceRouteResultsOperStatus object.")
_TraceRouteResultsTable_Object = MibTable
traceRouteResultsTable = _TraceRouteResultsTable_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 3)
)
if mibBuilder.loadTexts:
    traceRouteResultsTable.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteResultsTable.setDescription("Defines the Remote Operations Traceroute Results Table for keeping track of the status of a traceRouteCtlEntry. An entry is added to the traceRouteResultsTable when an traceRouteCtlEntry is started by successful transition of its traceRouteCtlAdminStatus object to enabled(1). If the object traceRouteCtlAdminStatus already has the value enabled(1), and if the corresponding traceRouteResultsOperStatus object has the value completed(3), then successfully writing enabled(1) to the object traceRouteCtlAdminStatus re-initializes the already existing entry in the traceRouteResultsTable. The values of objects in the re-initialized entry are the same as the values of objects in a new entry would be. An entry is removed from the traceRouteResultsTable when its corresponding traceRouteCtlEntry is deleted.")
_TraceRouteResultsEntry_Object = MibTableRow
traceRouteResultsEntry = _TraceRouteResultsEntry_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 3, 1)
)
traceRouteResultsEntry.setIndexNames(
    (0, "DISMAN-TRACEROUTE-MIB", "traceRouteCtlOwnerIndex"),
    (0, "DISMAN-TRACEROUTE-MIB", "traceRouteCtlTestName"),
)
if mibBuilder.loadTexts:
    traceRouteResultsEntry.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteResultsEntry.setDescription("Defines an entry in the traceRouteResultsTable. The traceRouteResultsTable has the same indexing as the traceRouteCtlTable so that a traceRouteResultsEntry corresponds to the traceRouteCtlEntry that caused it to be created.")


class _TraceRouteResultsOperStatus_Type(Integer32):
    """Custom type traceRouteResultsOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2),
          ("completed", 3))
    )


_TraceRouteResultsOperStatus_Type.__name__ = "Integer32"
_TraceRouteResultsOperStatus_Object = MibTableColumn
traceRouteResultsOperStatus = _TraceRouteResultsOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 3, 1, 1),
    _TraceRouteResultsOperStatus_Type()
)
traceRouteResultsOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteResultsOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteResultsOperStatus.setDescription("Reflects the operational state of an traceRouteCtlEntry: enabled(1) - Test is active. disabled(2) - Test has stopped. completed(3) - Test is completed.")
_TraceRouteResultsCurHopCount_Type = Gauge32
_TraceRouteResultsCurHopCount_Object = MibTableColumn
traceRouteResultsCurHopCount = _TraceRouteResultsCurHopCount_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 3, 1, 2),
    _TraceRouteResultsCurHopCount_Type()
)
traceRouteResultsCurHopCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteResultsCurHopCount.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteResultsCurHopCount.setUnits("hops")
if mibBuilder.loadTexts:
    traceRouteResultsCurHopCount.setDescription("Reflects the current TTL value (from 1 to 255) for a remote traceroute operation. Maximum TTL value is determined by traceRouteCtlMaxTtl.")
_TraceRouteResultsCurProbeCount_Type = Gauge32
_TraceRouteResultsCurProbeCount_Object = MibTableColumn
traceRouteResultsCurProbeCount = _TraceRouteResultsCurProbeCount_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 3, 1, 3),
    _TraceRouteResultsCurProbeCount_Type()
)
traceRouteResultsCurProbeCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteResultsCurProbeCount.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteResultsCurProbeCount.setUnits("probes")
if mibBuilder.loadTexts:
    traceRouteResultsCurProbeCount.setDescription("Reflects the current probe count (1..10) for a remote traceroute operation. The maximum probe count is determined by traceRouteCtlProbesPerHop.")
_TraceRouteResultsIpTgtAddrType_Type = InetAddressType
_TraceRouteResultsIpTgtAddrType_Object = MibTableColumn
traceRouteResultsIpTgtAddrType = _TraceRouteResultsIpTgtAddrType_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 3, 1, 4),
    _TraceRouteResultsIpTgtAddrType_Type()
)
traceRouteResultsIpTgtAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteResultsIpTgtAddrType.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteResultsIpTgtAddrType.setDescription("This object indicates the type of address stored in the corresponding traceRouteResultsIpTgtAddr object.")
_TraceRouteResultsIpTgtAddr_Type = InetAddress
_TraceRouteResultsIpTgtAddr_Object = MibTableColumn
traceRouteResultsIpTgtAddr = _TraceRouteResultsIpTgtAddr_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 3, 1, 5),
    _TraceRouteResultsIpTgtAddr_Type()
)
traceRouteResultsIpTgtAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteResultsIpTgtAddr.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteResultsIpTgtAddr.setDescription("This object reports the IP address associated with a traceRouteCtlTargetAddress value when the destination address is specified as a DNS name. The value of this object should be a zero-length octet string when a DNS name is not specified or when a specified DNS name fails to resolve.")
_TraceRouteResultsTestAttempts_Type = Gauge32
_TraceRouteResultsTestAttempts_Object = MibTableColumn
traceRouteResultsTestAttempts = _TraceRouteResultsTestAttempts_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 3, 1, 6),
    _TraceRouteResultsTestAttempts_Type()
)
traceRouteResultsTestAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteResultsTestAttempts.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteResultsTestAttempts.setUnits("tests")
if mibBuilder.loadTexts:
    traceRouteResultsTestAttempts.setDescription("The current number of attempts to determine a path to a target. The value of this object MUST be started at 0.")
_TraceRouteResultsTestSuccesses_Type = Gauge32
_TraceRouteResultsTestSuccesses_Object = MibTableColumn
traceRouteResultsTestSuccesses = _TraceRouteResultsTestSuccesses_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 3, 1, 7),
    _TraceRouteResultsTestSuccesses_Type()
)
traceRouteResultsTestSuccesses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteResultsTestSuccesses.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteResultsTestSuccesses.setUnits("tests")
if mibBuilder.loadTexts:
    traceRouteResultsTestSuccesses.setDescription("The current number of attempts to determine a path to a target that have succeeded. The value of this object MUST be reported as 0 when no attempts have succeeded.")
_TraceRouteResultsLastGoodPath_Type = DateAndTime
_TraceRouteResultsLastGoodPath_Object = MibTableColumn
traceRouteResultsLastGoodPath = _TraceRouteResultsLastGoodPath_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 3, 1, 8),
    _TraceRouteResultsLastGoodPath_Type()
)
traceRouteResultsLastGoodPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteResultsLastGoodPath.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteResultsLastGoodPath.setDescription("The date and time when the last complete path was determined. A path is complete if responses were received or timeout occurred for each hop on the path; i.e., for each TTL value from the value of the corresponding traceRouteCtlInitialTtl object up to the end of the path or (if no reply from the target IP address was received) up to the value of the corresponding traceRouteCtlMaxTtl object.")
_TraceRouteProbeHistoryTable_Object = MibTable
traceRouteProbeHistoryTable = _TraceRouteProbeHistoryTable_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 4)
)
if mibBuilder.loadTexts:
    traceRouteProbeHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryTable.setDescription("Defines the Remote Operations Traceroute Results Table for storing the results of a traceroute operation. An implementation of this MIB will remove the oldest entry in the traceRouteProbeHistoryTable of the corresponding entry in the traceRouteCtlTable to allow the addition of a new entry once the number of rows in the traceRouteProbeHistoryTable reaches the value specified by traceRouteCtlMaxRows for the corresponding entry in the traceRouteCtlTable.")
_TraceRouteProbeHistoryEntry_Object = MibTableRow
traceRouteProbeHistoryEntry = _TraceRouteProbeHistoryEntry_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 4, 1)
)
traceRouteProbeHistoryEntry.setIndexNames(
    (0, "DISMAN-TRACEROUTE-MIB", "traceRouteCtlOwnerIndex"),
    (0, "DISMAN-TRACEROUTE-MIB", "traceRouteCtlTestName"),
    (0, "DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryIndex"),
    (0, "DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryHopIndex"),
    (0, "DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryProbeIndex"),
)
if mibBuilder.loadTexts:
    traceRouteProbeHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryEntry.setDescription("Defines a table for storing the results of a traceroute operation. Entries in this table are limited by the value of the corresponding traceRouteCtlMaxRows object. The first two index elements identify the traceRouteCtlEntry that a traceRouteProbeHistoryEntry belongs to. The third index element selects a single traceroute operation result. The fourth and fifth indexes select the hop and the probe for a particular traceroute operation.")


class _TraceRouteProbeHistoryIndex_Type(Unsigned32):
    """Custom type traceRouteProbeHistoryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_TraceRouteProbeHistoryIndex_Type.__name__ = "Unsigned32"
_TraceRouteProbeHistoryIndex_Object = MibTableColumn
traceRouteProbeHistoryIndex = _TraceRouteProbeHistoryIndex_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 4, 1, 1),
    _TraceRouteProbeHistoryIndex_Type()
)
traceRouteProbeHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryIndex.setDescription("An entry in this table is created when the result of a traceroute probe is determined. The initial 2 instance identifier index values identify the traceRouteCtlEntry that a probe result (traceRouteProbeHistoryEntry) belongs to. An entry is removed from this table when its corresponding traceRouteCtlEntry is deleted. An implementation MUST start assigning traceRouteProbeHistoryIndex values at 1 and wrap after exceeding the maximum possible value, as defined by the limit of this object ('ffffffff'h).")


class _TraceRouteProbeHistoryHopIndex_Type(Unsigned32):
    """Custom type traceRouteProbeHistoryHopIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_TraceRouteProbeHistoryHopIndex_Type.__name__ = "Unsigned32"
_TraceRouteProbeHistoryHopIndex_Object = MibTableColumn
traceRouteProbeHistoryHopIndex = _TraceRouteProbeHistoryHopIndex_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 4, 1, 2),
    _TraceRouteProbeHistoryHopIndex_Type()
)
traceRouteProbeHistoryHopIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryHopIndex.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryHopIndex.setDescription("Indicates which hop in a traceroute path the probe's results are for. The value of this object is initially determined by the value of traceRouteCtlInitialTtl.")


class _TraceRouteProbeHistoryProbeIndex_Type(Unsigned32):
    """Custom type traceRouteProbeHistoryProbeIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_TraceRouteProbeHistoryProbeIndex_Type.__name__ = "Unsigned32"
_TraceRouteProbeHistoryProbeIndex_Object = MibTableColumn
traceRouteProbeHistoryProbeIndex = _TraceRouteProbeHistoryProbeIndex_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 4, 1, 3),
    _TraceRouteProbeHistoryProbeIndex_Type()
)
traceRouteProbeHistoryProbeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryProbeIndex.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryProbeIndex.setDescription("Indicates the index of a probe for a particular hop in a traceroute path. The number of probes per hop is determined by the value of the corresponding traceRouteCtlProbesPerHop object.")
_TraceRouteProbeHistoryHAddrType_Type = InetAddressType
_TraceRouteProbeHistoryHAddrType_Object = MibTableColumn
traceRouteProbeHistoryHAddrType = _TraceRouteProbeHistoryHAddrType_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 4, 1, 4),
    _TraceRouteProbeHistoryHAddrType_Type()
)
traceRouteProbeHistoryHAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryHAddrType.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryHAddrType.setDescription("This objects indicates the type of address stored in the corresponding traceRouteProbeHistoryHAddr object.")
_TraceRouteProbeHistoryHAddr_Type = InetAddress
_TraceRouteProbeHistoryHAddr_Object = MibTableColumn
traceRouteProbeHistoryHAddr = _TraceRouteProbeHistoryHAddr_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 4, 1, 5),
    _TraceRouteProbeHistoryHAddr_Type()
)
traceRouteProbeHistoryHAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryHAddr.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryHAddr.setDescription("The address of a hop in a traceroute path. This object is not allowed to be a DNS name. The value of the corresponding object, traceRouteProbeHistoryHAddrType, indicates this object's IP address type.")
_TraceRouteProbeHistoryResponse_Type = Unsigned32
_TraceRouteProbeHistoryResponse_Object = MibTableColumn
traceRouteProbeHistoryResponse = _TraceRouteProbeHistoryResponse_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 4, 1, 6),
    _TraceRouteProbeHistoryResponse_Type()
)
traceRouteProbeHistoryResponse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryResponse.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryResponse.setUnits("milliseconds")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryResponse.setDescription("The amount of time measured in milliseconds from when a probe was sent to when its response was received or when it timed out. The value of this object is reported as 0 when it is not possible to transmit a probe.")
_TraceRouteProbeHistoryStatus_Type = OperationResponseStatus
_TraceRouteProbeHistoryStatus_Object = MibTableColumn
traceRouteProbeHistoryStatus = _TraceRouteProbeHistoryStatus_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 4, 1, 7),
    _TraceRouteProbeHistoryStatus_Type()
)
traceRouteProbeHistoryStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryStatus.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryStatus.setDescription("The result of a traceroute operation made by a remote host for a particular probe.")
_TraceRouteProbeHistoryLastRC_Type = Integer32
_TraceRouteProbeHistoryLastRC_Object = MibTableColumn
traceRouteProbeHistoryLastRC = _TraceRouteProbeHistoryLastRC_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 4, 1, 8),
    _TraceRouteProbeHistoryLastRC_Type()
)
traceRouteProbeHistoryLastRC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryLastRC.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryLastRC.setDescription("The last implementation-method-specific reply code received. Traceroute is usually implemented by transmitting a series of probe packets with increasing time-to-live values. A probe packet is a UDP datagram encapsulated into an IP packet. Each hop in a path to the target (destination) host rejects the probe packets (probe's TTL too small, ICMP reply) until either the maximum TTL is exceeded or the target host is received.")
_TraceRouteProbeHistoryTime_Type = DateAndTime
_TraceRouteProbeHistoryTime_Object = MibTableColumn
traceRouteProbeHistoryTime = _TraceRouteProbeHistoryTime_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 4, 1, 9),
    _TraceRouteProbeHistoryTime_Type()
)
traceRouteProbeHistoryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryTime.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteProbeHistoryTime.setDescription("Timestamp for when this probe's results were determined.")
_TraceRouteHopsTable_Object = MibTable
traceRouteHopsTable = _TraceRouteHopsTable_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 5)
)
if mibBuilder.loadTexts:
    traceRouteHopsTable.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsTable.setDescription("Defines the Remote Operations Traceroute Hop Table for keeping track of the results of traceroute tests on a per-hop basis.")
_TraceRouteHopsEntry_Object = MibTableRow
traceRouteHopsEntry = _TraceRouteHopsEntry_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 5, 1)
)
traceRouteHopsEntry.setIndexNames(
    (0, "DISMAN-TRACEROUTE-MIB", "traceRouteCtlOwnerIndex"),
    (0, "DISMAN-TRACEROUTE-MIB", "traceRouteCtlTestName"),
    (0, "DISMAN-TRACEROUTE-MIB", "traceRouteHopsHopIndex"),
)
if mibBuilder.loadTexts:
    traceRouteHopsEntry.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsEntry.setDescription("Defines an entry in the traceRouteHopsTable. The first two index elements identify the traceRouteCtlEntry that a traceRouteHopsEntry belongs to. The third index element, traceRouteHopsHopIndex, selects a hop in a traceroute path.")


class _TraceRouteHopsHopIndex_Type(Unsigned32):
    """Custom type traceRouteHopsHopIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_TraceRouteHopsHopIndex_Type.__name__ = "Unsigned32"
_TraceRouteHopsHopIndex_Object = MibTableColumn
traceRouteHopsHopIndex = _TraceRouteHopsHopIndex_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 5, 1, 1),
    _TraceRouteHopsHopIndex_Type()
)
traceRouteHopsHopIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    traceRouteHopsHopIndex.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsHopIndex.setDescription("Specifies the hop index for a traceroute hop. Values for this object with respect to the same traceRouteCtlOwnerIndex and traceRouteCtlTestName MUST start at 1 and be given increasing values for subsequent hops. The value of traceRouteHopsHopIndex is not necessarily the number of the hop on the traced path. The traceRouteHopsTable keeps the current traceroute path per traceRouteCtlEntry if enabled by setting the corresponding traceRouteCtlCreateHopsEntries to true(1). All hops (traceRouteHopsTable entries) in a traceroute path MUST be updated at the same time when a traceroute operation is completed. Care needs to be applied when a path either changes or can't be determined. The initial portion of the path, up to the first hop change, MUST retain the same traceRouteHopsHopIndex values. The remaining portion of the path SHOULD be assigned new traceRouteHopsHopIndex values.")
_TraceRouteHopsIpTgtAddressType_Type = InetAddressType
_TraceRouteHopsIpTgtAddressType_Object = MibTableColumn
traceRouteHopsIpTgtAddressType = _TraceRouteHopsIpTgtAddressType_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 5, 1, 2),
    _TraceRouteHopsIpTgtAddressType_Type()
)
traceRouteHopsIpTgtAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteHopsIpTgtAddressType.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsIpTgtAddressType.setDescription("This object indicates the type of address stored in the corresponding traceRouteHopsIpTgtAddress object.")
_TraceRouteHopsIpTgtAddress_Type = InetAddress
_TraceRouteHopsIpTgtAddress_Object = MibTableColumn
traceRouteHopsIpTgtAddress = _TraceRouteHopsIpTgtAddress_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 5, 1, 3),
    _TraceRouteHopsIpTgtAddress_Type()
)
traceRouteHopsIpTgtAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteHopsIpTgtAddress.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsIpTgtAddress.setDescription("This object reports the IP address associated with the hop. A value for this object should be reported as a numeric IP address, not as a DNS name. The address type (InetAddressType) that relates to this object is specified by the corresponding value of pingCtlSourceAddressType.")
_TraceRouteHopsMinRtt_Type = Unsigned32
_TraceRouteHopsMinRtt_Object = MibTableColumn
traceRouteHopsMinRtt = _TraceRouteHopsMinRtt_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 5, 1, 4),
    _TraceRouteHopsMinRtt_Type()
)
traceRouteHopsMinRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteHopsMinRtt.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsMinRtt.setDescription("The minimum traceroute round-trip-time (RTT) received for this hop. A value of 0 for this object implies that no RTT has been received.")
_TraceRouteHopsMaxRtt_Type = Unsigned32
_TraceRouteHopsMaxRtt_Object = MibTableColumn
traceRouteHopsMaxRtt = _TraceRouteHopsMaxRtt_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 5, 1, 5),
    _TraceRouteHopsMaxRtt_Type()
)
traceRouteHopsMaxRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteHopsMaxRtt.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsMaxRtt.setDescription("The maximum traceroute round-trip-time (RTT) received for this hop. A value of 0 for this object implies that no RTT has been received.")
_TraceRouteHopsAverageRtt_Type = Unsigned32
_TraceRouteHopsAverageRtt_Object = MibTableColumn
traceRouteHopsAverageRtt = _TraceRouteHopsAverageRtt_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 5, 1, 6),
    _TraceRouteHopsAverageRtt_Type()
)
traceRouteHopsAverageRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteHopsAverageRtt.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsAverageRtt.setDescription("The current average traceroute round-trip-time (RTT) for this hop.")
_TraceRouteHopsRttSumOfSquares_Type = Unsigned32
_TraceRouteHopsRttSumOfSquares_Object = MibTableColumn
traceRouteHopsRttSumOfSquares = _TraceRouteHopsRttSumOfSquares_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 5, 1, 7),
    _TraceRouteHopsRttSumOfSquares_Type()
)
traceRouteHopsRttSumOfSquares.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteHopsRttSumOfSquares.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsRttSumOfSquares.setDescription("This object contains the sum of the squares of all round-trip-times received for this hop. Its purpose is to enable standard deviation calculation.")
_TraceRouteHopsSentProbes_Type = Unsigned32
_TraceRouteHopsSentProbes_Object = MibTableColumn
traceRouteHopsSentProbes = _TraceRouteHopsSentProbes_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 5, 1, 8),
    _TraceRouteHopsSentProbes_Type()
)
traceRouteHopsSentProbes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteHopsSentProbes.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsSentProbes.setDescription("The value of this object reflects the number of probes sent for this hop during this traceroute test. The value of this object should start at 0.")
_TraceRouteHopsProbeResponses_Type = Unsigned32
_TraceRouteHopsProbeResponses_Object = MibTableColumn
traceRouteHopsProbeResponses = _TraceRouteHopsProbeResponses_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 5, 1, 9),
    _TraceRouteHopsProbeResponses_Type()
)
traceRouteHopsProbeResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteHopsProbeResponses.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsProbeResponses.setDescription("Number of responses received for this hop during this traceroute test. This value of this object should start at 0.")
_TraceRouteHopsLastGoodProbe_Type = DateAndTime
_TraceRouteHopsLastGoodProbe_Object = MibTableColumn
traceRouteHopsLastGoodProbe = _TraceRouteHopsLastGoodProbe_Object(
    (1, 3, 6, 1, 2, 1, 81, 1, 5, 1, 10),
    _TraceRouteHopsLastGoodProbe_Type()
)
traceRouteHopsLastGoodProbe.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    traceRouteHopsLastGoodProbe.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsLastGoodProbe.setDescription("Date and time at which the last response was received for a probe for this hop during this traceroute test.")
_TraceRouteConformance_ObjectIdentity = ObjectIdentity
traceRouteConformance = _TraceRouteConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 81, 2)
)
_TraceRouteCompliances_ObjectIdentity = ObjectIdentity
traceRouteCompliances = _TraceRouteCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 81, 2, 1)
)
_TraceRouteGroups_ObjectIdentity = ObjectIdentity
traceRouteGroups = _TraceRouteGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 81, 2, 2)
)
_TraceRouteImplementationTypeDomains_ObjectIdentity = ObjectIdentity
traceRouteImplementationTypeDomains = _TraceRouteImplementationTypeDomains_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 81, 3)
)
_TraceRouteUsingUdpProbes_ObjectIdentity = ObjectIdentity
traceRouteUsingUdpProbes = _TraceRouteUsingUdpProbes_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 81, 3, 1)
)
if mibBuilder.loadTexts:
    traceRouteUsingUdpProbes.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteUsingUdpProbes.setDescription("Indicates that an implementation is using UDP probes to perform the traceroute operation.")

# Managed Objects groups

traceRouteGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 81, 2, 2, 1)
)
traceRouteGroup.setObjects(
      *(("DISMAN-TRACEROUTE-MIB", "traceRouteMaxConcurrentRequests"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTargetAddressType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTargetAddress"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlByPassRouteTable"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlDataSize"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTimeOut"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlProbesPerHop"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlPort"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlMaxTtl"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlDSField"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlSourceAddressType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlSourceAddress"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlIfIndex"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlMiscOptions"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlMaxFailures"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlDontFragment"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlInitialTtl"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlFrequency"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlStorageType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlAdminStatus"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlMaxRows"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTrapGeneration"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlDescr"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlCreateHopsEntries"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlRowStatus"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsOperStatus"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsCurHopCount"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsCurProbeCount"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsIpTgtAddrType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsIpTgtAddr"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsTestAttempts"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsTestSuccesses"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryHAddrType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryHAddr"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryResponse"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryStatus"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryLastRC"))
)
if mibBuilder.loadTexts:
    traceRouteGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    traceRouteGroup.setDescription("The group of objects that constitute the remote traceroute operation.")

traceRouteTimeStampGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 81, 2, 2, 2)
)
traceRouteTimeStampGroup.setObjects(
      *(("DISMAN-TRACEROUTE-MIB", "traceRouteResultsLastGoodPath"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryTime"))
)
if mibBuilder.loadTexts:
    traceRouteTimeStampGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    traceRouteTimeStampGroup.setDescription("The group of DateAndTime objects.")

traceRouteHopsTableGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 81, 2, 2, 4)
)
traceRouteHopsTableGroup.setObjects(
      *(("DISMAN-TRACEROUTE-MIB", "traceRouteHopsIpTgtAddressType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHopsIpTgtAddress"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHopsMinRtt"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHopsMaxRtt"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHopsAverageRtt"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHopsRttSumOfSquares"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHopsSentProbes"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHopsProbeResponses"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHopsLastGoodProbe"))
)
if mibBuilder.loadTexts:
    traceRouteHopsTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHopsTableGroup.setDescription("The group of objects that constitute the traceRouteHopsTable.")

traceRouteMinimumGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 81, 2, 2, 5)
)
traceRouteMinimumGroup.setObjects(
      *(("DISMAN-TRACEROUTE-MIB", "traceRouteMaxConcurrentRequests"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTargetAddressType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTargetAddress"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlByPassRouteTable"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlDataSize"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTimeOut"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlProbesPerHop"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlPort"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlMaxTtl"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlDSField"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlSourceAddressType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlSourceAddress"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlIfIndex"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlMiscOptions"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlMaxFailures"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlDontFragment"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlInitialTtl"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlFrequency"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlStorageType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlAdminStatus"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlMaxRows"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTrapGeneration"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlDescr"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlCreateHopsEntries"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsOperStatus"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsCurHopCount"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsCurProbeCount"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsIpTgtAddrType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsIpTgtAddr"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsTestAttempts"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsTestSuccesses"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsLastGoodPath"))
)
if mibBuilder.loadTexts:
    traceRouteMinimumGroup.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteMinimumGroup.setDescription("The group of objects that constitute the remote traceroute operation.")

traceRouteCtlRowStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 81, 2, 2, 6)
)
traceRouteCtlRowStatusGroup.setObjects(
    ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlRowStatus")
)
if mibBuilder.loadTexts:
    traceRouteCtlRowStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteCtlRowStatusGroup.setDescription("The RowStatus object of the traceRouteCtlTable.")

traceRouteHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 81, 2, 2, 7)
)
traceRouteHistoryGroup.setObjects(
      *(("DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryHAddrType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryHAddr"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryResponse"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryStatus"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryLastRC"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteProbeHistoryTime"))
)
if mibBuilder.loadTexts:
    traceRouteHistoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    traceRouteHistoryGroup.setDescription("The group of objects that constitute the history capability.")


# Notification objects

traceRoutePathChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 81, 0, 1)
)
traceRoutePathChange.setObjects(
      *(("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTargetAddressType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTargetAddress"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsIpTgtAddrType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsIpTgtAddr"))
)
if mibBuilder.loadTexts:
    traceRoutePathChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    traceRoutePathChange.setDescription("The path to a target has changed.")

traceRouteTestFailed = NotificationType(
    (1, 3, 6, 1, 2, 1, 81, 0, 2)
)
traceRouteTestFailed.setObjects(
      *(("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTargetAddressType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTargetAddress"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsIpTgtAddrType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsIpTgtAddr"))
)
if mibBuilder.loadTexts:
    traceRouteTestFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    traceRouteTestFailed.setDescription("Could not determine the path to a target.")

traceRouteTestCompleted = NotificationType(
    (1, 3, 6, 1, 2, 1, 81, 0, 3)
)
traceRouteTestCompleted.setObjects(
      *(("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTargetAddressType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlTargetAddress"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsIpTgtAddrType"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteResultsIpTgtAddr"))
)
if mibBuilder.loadTexts:
    traceRouteTestCompleted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    traceRouteTestCompleted.setDescription("The path to a target has just been determined.")


# Notifications groups

traceRouteNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 81, 2, 2, 3)
)
traceRouteNotificationsGroup.setObjects(
      *(("DISMAN-TRACEROUTE-MIB", "traceRoutePathChange"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteTestFailed"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteTestCompleted"))
)
if mibBuilder.loadTexts:
    traceRouteNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    traceRouteNotificationsGroup.setDescription("The notifications that are required to be supported by implementations of this MIB.")


# Agent capabilities


# Module compliance

traceRouteCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 81, 2, 1, 1)
)
traceRouteCompliance.setObjects(
      *(("DISMAN-TRACEROUTE-MIB", "traceRouteGroup"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteTimeStampGroup"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteNotificationsGroup"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHopsTableGroup"))
)
if mibBuilder.loadTexts:
    traceRouteCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    traceRouteCompliance.setDescription("The compliance statement for the DISMAN-TRACEROUTE-MIB. This compliance statement has been deprecated because the traceRouteGroup and the traceRouteTimeStampGroup have been split and deprecated. The traceRouteFullCompliance is semantically identical to the deprecated traceRouteCompliance statement.")

traceRouteFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 81, 2, 1, 2)
)
traceRouteFullCompliance.setObjects(
      *(("DISMAN-TRACEROUTE-MIB", "traceRouteMinimumGroup"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlRowStatusGroup"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHistoryGroup"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHopsTableGroup"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteNotificationsGroup"))
)
if mibBuilder.loadTexts:
    traceRouteFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    traceRouteFullCompliance.setDescription("The compliance statement for SNMP entities that fully implement the DISMAN-TRACEROUTE-MIB.")

traceRouteMinimumCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 81, 2, 1, 3)
)
traceRouteMinimumCompliance.setObjects(
      *(("DISMAN-TRACEROUTE-MIB", "traceRouteMinimumGroup"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteCtlRowStatusGroup"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHistoryGroup"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteHopsTableGroup"),
        ("DISMAN-TRACEROUTE-MIB", "traceRouteNotificationsGroup"))
)
if mibBuilder.loadTexts:
    traceRouteMinimumCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    traceRouteMinimumCompliance.setDescription("The minimum compliance statement for SNMP entities which implement the minimal subset of the DISMAN-TRACEROUTE-MIB. Implementors might choose this subset for small devices with limited resources.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DISMAN-TRACEROUTE-MIB",
    **{"traceRouteMIB": traceRouteMIB,
       "traceRouteNotifications": traceRouteNotifications,
       "traceRoutePathChange": traceRoutePathChange,
       "traceRouteTestFailed": traceRouteTestFailed,
       "traceRouteTestCompleted": traceRouteTestCompleted,
       "traceRouteObjects": traceRouteObjects,
       "traceRouteMaxConcurrentRequests": traceRouteMaxConcurrentRequests,
       "traceRouteCtlTable": traceRouteCtlTable,
       "traceRouteCtlEntry": traceRouteCtlEntry,
       "traceRouteCtlOwnerIndex": traceRouteCtlOwnerIndex,
       "traceRouteCtlTestName": traceRouteCtlTestName,
       "traceRouteCtlTargetAddressType": traceRouteCtlTargetAddressType,
       "traceRouteCtlTargetAddress": traceRouteCtlTargetAddress,
       "traceRouteCtlByPassRouteTable": traceRouteCtlByPassRouteTable,
       "traceRouteCtlDataSize": traceRouteCtlDataSize,
       "traceRouteCtlTimeOut": traceRouteCtlTimeOut,
       "traceRouteCtlProbesPerHop": traceRouteCtlProbesPerHop,
       "traceRouteCtlPort": traceRouteCtlPort,
       "traceRouteCtlMaxTtl": traceRouteCtlMaxTtl,
       "traceRouteCtlDSField": traceRouteCtlDSField,
       "traceRouteCtlSourceAddressType": traceRouteCtlSourceAddressType,
       "traceRouteCtlSourceAddress": traceRouteCtlSourceAddress,
       "traceRouteCtlIfIndex": traceRouteCtlIfIndex,
       "traceRouteCtlMiscOptions": traceRouteCtlMiscOptions,
       "traceRouteCtlMaxFailures": traceRouteCtlMaxFailures,
       "traceRouteCtlDontFragment": traceRouteCtlDontFragment,
       "traceRouteCtlInitialTtl": traceRouteCtlInitialTtl,
       "traceRouteCtlFrequency": traceRouteCtlFrequency,
       "traceRouteCtlStorageType": traceRouteCtlStorageType,
       "traceRouteCtlAdminStatus": traceRouteCtlAdminStatus,
       "traceRouteCtlDescr": traceRouteCtlDescr,
       "traceRouteCtlMaxRows": traceRouteCtlMaxRows,
       "traceRouteCtlTrapGeneration": traceRouteCtlTrapGeneration,
       "traceRouteCtlCreateHopsEntries": traceRouteCtlCreateHopsEntries,
       "traceRouteCtlType": traceRouteCtlType,
       "traceRouteCtlRowStatus": traceRouteCtlRowStatus,
       "traceRouteResultsTable": traceRouteResultsTable,
       "traceRouteResultsEntry": traceRouteResultsEntry,
       "traceRouteResultsOperStatus": traceRouteResultsOperStatus,
       "traceRouteResultsCurHopCount": traceRouteResultsCurHopCount,
       "traceRouteResultsCurProbeCount": traceRouteResultsCurProbeCount,
       "traceRouteResultsIpTgtAddrType": traceRouteResultsIpTgtAddrType,
       "traceRouteResultsIpTgtAddr": traceRouteResultsIpTgtAddr,
       "traceRouteResultsTestAttempts": traceRouteResultsTestAttempts,
       "traceRouteResultsTestSuccesses": traceRouteResultsTestSuccesses,
       "traceRouteResultsLastGoodPath": traceRouteResultsLastGoodPath,
       "traceRouteProbeHistoryTable": traceRouteProbeHistoryTable,
       "traceRouteProbeHistoryEntry": traceRouteProbeHistoryEntry,
       "traceRouteProbeHistoryIndex": traceRouteProbeHistoryIndex,
       "traceRouteProbeHistoryHopIndex": traceRouteProbeHistoryHopIndex,
       "traceRouteProbeHistoryProbeIndex": traceRouteProbeHistoryProbeIndex,
       "traceRouteProbeHistoryHAddrType": traceRouteProbeHistoryHAddrType,
       "traceRouteProbeHistoryHAddr": traceRouteProbeHistoryHAddr,
       "traceRouteProbeHistoryResponse": traceRouteProbeHistoryResponse,
       "traceRouteProbeHistoryStatus": traceRouteProbeHistoryStatus,
       "traceRouteProbeHistoryLastRC": traceRouteProbeHistoryLastRC,
       "traceRouteProbeHistoryTime": traceRouteProbeHistoryTime,
       "traceRouteHopsTable": traceRouteHopsTable,
       "traceRouteHopsEntry": traceRouteHopsEntry,
       "traceRouteHopsHopIndex": traceRouteHopsHopIndex,
       "traceRouteHopsIpTgtAddressType": traceRouteHopsIpTgtAddressType,
       "traceRouteHopsIpTgtAddress": traceRouteHopsIpTgtAddress,
       "traceRouteHopsMinRtt": traceRouteHopsMinRtt,
       "traceRouteHopsMaxRtt": traceRouteHopsMaxRtt,
       "traceRouteHopsAverageRtt": traceRouteHopsAverageRtt,
       "traceRouteHopsRttSumOfSquares": traceRouteHopsRttSumOfSquares,
       "traceRouteHopsSentProbes": traceRouteHopsSentProbes,
       "traceRouteHopsProbeResponses": traceRouteHopsProbeResponses,
       "traceRouteHopsLastGoodProbe": traceRouteHopsLastGoodProbe,
       "traceRouteConformance": traceRouteConformance,
       "traceRouteCompliances": traceRouteCompliances,
       "traceRouteCompliance": traceRouteCompliance,
       "traceRouteFullCompliance": traceRouteFullCompliance,
       "traceRouteMinimumCompliance": traceRouteMinimumCompliance,
       "traceRouteGroups": traceRouteGroups,
       "traceRouteGroup": traceRouteGroup,
       "traceRouteTimeStampGroup": traceRouteTimeStampGroup,
       "traceRouteNotificationsGroup": traceRouteNotificationsGroup,
       "traceRouteHopsTableGroup": traceRouteHopsTableGroup,
       "traceRouteMinimumGroup": traceRouteMinimumGroup,
       "traceRouteCtlRowStatusGroup": traceRouteCtlRowStatusGroup,
       "traceRouteHistoryGroup": traceRouteHistoryGroup,
       "traceRouteImplementationTypeDomains": traceRouteImplementationTypeDomains,
       "traceRouteUsingUdpProbes": traceRouteUsingUdpProbes}
)
